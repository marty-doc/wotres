# gui.Scaleform.daapi.view.battle.shared.page

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.page
- **Objects:** 201
- **Updated:** 2026-12-02 11:00:50

## Objects

### gui.Scaleform.daapi.view.battle.shared.page

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/page.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattlePageBusinessHandler", 
    "BattlePageMeta", 
    "BattleReplay", 
    "BattleSharedLayoutType", 
    "BigWorld", 
    "CROSSHAIR_VIEW_ID", 
    "ComponentsConfig", 
    "EVENT_BUS_SCOPE", 
    "EventsSubscriber", 
    "IBattleSessionProvider", 
    "IComponentsConfig", 
    "IGameplayLogic", 
    "IPrebattleHintsController", 
    "ISettingsCore", 
    "PackageBusinessHandler", 
    "PlayerEventID", 
    "SPECTATOR_MODE", 
    "SPGAim", 
    "SharedPage", 
    "VIEW_ALIAS", 
    "VIEW_COMPONENT_RULE", 
    "WindowLayer", 
    "_ALIASES", 
    "_HIT_DIRECTION_COMPONENTS_CONFIG", 
    "_HitDirectionComponentsConfig", 
    "_SHARED_COMPONENTS_CONFIG", 
    "_SharedComponentsConfig", 
    "_logger", 
    "absolute_import", 
    "aih_constants", 
    "aih_global_binding", 
    "app_settings", 
    "avatar_getter", 
    "crosshair", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "indicators", 
    "kill_cam_sound_player", 
    "logging", 
    "markers2d", 
    "typing", 
    "uniprof"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_loadPage"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler._loadPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "as_checkDAAPIS", 
    "as_createRoleDescriptionS", 
    "as_getComponentsVisibilityS", 
    "as_isComponentVisibleS", 
    "as_onPostmortemActiveS", 
    "as_setArtyShotIndicatorFlagS", 
    "as_setComponentsVisibilityS", 
    "as_setComponentsVisibilityWithFadeS", 
    "as_setLayoutS", 
    "as_toggleCtrlPressFlagS", 
    "as_togglePiercingPanelS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_checkDAAPIS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_createRoleDescriptionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_getComponentsVisibilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_isComponentVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_onPostmortemActiveS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPostMortem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setArtyShotIndicatorFlagS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setComponentsVisibilityS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, hidden)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setComponentsVisibilityWithFadeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, hidden)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setLayoutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layoutId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_toggleCtrlPressFlagS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCtrlPressed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_togglePiercingPanelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta"
}

### gui.Scaleform.daapi.view.battle.shared.page.BattleSharedLayoutType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_PAGE", 
    "CROSSHAIR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.CROSSHAIR_VIEW_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig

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

### gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig._ComponentsConfig__doAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.getViewsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.overrideViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, override)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.addCallbackOnUnsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.subscribeToContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.subscribeToEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.unsubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getConfig", 
    "getViewsConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig.getViewsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.addControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, strategy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.removeControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.battle.shared.page.PlayerEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.SPECTATOR_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FOLLOW", 
    "FREECAM", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.SPGAim

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AIM_ENTRANCE_MODE", 
    "AUTO_CHANGE_AIM_MODE", 
    "SHOTS_RESULT_INDICATOR", 
    "SPG_SCALE_WIDGET", 
    "SPG_STRATEGIC_CAM_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "_SharedPage__destroyTimersListener", 
    "_SharedPage__handleBattleLoading", 
    "_SharedPage__handleCalloutDisplayEvent", 
    "_SharedPage__handleDeathCamHiddenEvent", 
    "_SharedPage__handleDeathCamSpectatorModeEvent", 
    "_SharedPage__handleHideBtnHint", 
    "_SharedPage__handleHideCursor", 
    "_SharedPage__handleHideExternals", 
    "_SharedPage__handleLobbyEvent", 
    "_SharedPage__handleShowBtnHint", 
    "_SharedPage__handleShowCursor", 
    "_SharedPage__handleShowExternals", 
    "_SharedPage__isOptionalComponentVisible", 
    "_SharedPage__onCrosshairViewChanged", 
    "_SharedPage__onKillCamStateChanged", 
    "_SharedPage__onSettingsChanged", 
    "_SharedPage__onSettingsReady", 
    "_SharedPage__prebattleHints", 
    "_SharedPage__setArtyShotIndicatorFlag", 
    "_SharedPage__settingsCore", 
    "_SharedPage__toggleDebugPiercingPanel", 
    "_addDefaultHitDirectionController", 
    "_canShowPostmortemTips", 
    "_changeCtrlMode", 
    "_dispose", 
    "_handleGUIToggled", 
    "_handleHelpEvent", 
    "_handleRadialMenuCmd", 
    "_handleToggleFullStats", 
    "_handleToggleFullStatsPersonalReserves", 
    "_handleToggleFullStatsQuestProgress", 
    "_hasBattleMessenger", 
    "_onAvatarCtrlModeChanged", 
    "_onBattleLoadingFinish", 
    "_onBattleLoadingStart", 
    "_onDestroyTimerFinish", 
    "_onDestroyTimerStart", 
    "_onKillCamCtrlModeActivated", 
    "_onKillCamSimulationFinish", 
    "_onKillCamSimulationStart", 
    "_onPostMortemReload", 
    "_onPostMortemSwitched", 
    "_onRegisterFlashComponent", 
    "_onRespawnBaseMoving", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_processCallout", 
    "_processHint", 
    "_reloadPostmortem", 
    "_setComponentsVisibility", 
    "_setComponentsVisibilityWithFade", 
    "_setupLayout", 
    "_startBattleSession", 
    "_stopBattleSession", 
    "_switchToPostmortem", 
    "_toggleGuiVisible", 
    "gameplay", 
    "hideEverythingButTimer", 
    "isGuiVisible", 
    "reload", 
    "restoreFromPrebattleHighlights", 
    "sessionProvider", 
    "setComponentsVisibilityWithFade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattlePageMeta.BattlePageMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__destroyTimersListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleCalloutDisplayEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleDeathCamHiddenEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideBtnHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideExternals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleLobbyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowBtnHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowExternals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__isOptionalComponentVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onKillCamStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onSettingsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__setArtyShotIndicatorFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__toggleDebugPiercingPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._addDefaultHitDirectionController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._canShowPostmortemTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._changeCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleGUIToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleHelpEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleRadialMenuCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStatsPersonalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStatsQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._hasBattleMessenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onAvatarCtrlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onBattleLoadingFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onBattleLoadingStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onDestroyTimerFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onDestroyTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamCtrlModeActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamSimulationFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamSimulationStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onPostMortemReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._processCallout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, needShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._processHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, needShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._reloadPostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setComponentsVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setComponentsVisibilityWithFade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._startBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._stopBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage._toggleGuiVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage.hideEverythingButTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage.isGuiVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage.restoreFromPrebattleHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.SharedPage.setComponentsVisibilityWithFade

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.page.SharedPage"
}

### gui.Scaleform.daapi.view.battle.shared.page.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.battle.shared.page.VIEW_COMPONENT_RULE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NONE", 
    "PROXY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.page._ALIASES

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

### gui.Scaleform.daapi.view.battle.shared.page._HIT_DIRECTION_COMPONENTS_CONFIG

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
  "class": "gui.Scaleform.daapi.view.battle.shared.page._HitDirectionComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page._HitDirectionComponentsConfig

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

### gui.Scaleform.daapi.view.battle.shared.page._SHARED_COMPONENTS_CONFIG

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
  "class": "gui.Scaleform.daapi.view.battle.shared.page._SharedComponentsConfig"
}

### gui.Scaleform.daapi.view.battle.shared.page._SharedComponentsConfig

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

### gui.Scaleform.daapi.view.battle.shared.page._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.page._SharedComponentsConfig - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.page._SharedComponentsConfig (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageBusinessHandler._loadPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig._ComponentsConfig__doAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.getViewsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig.overrideViews (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page.SPGAim - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page.BattleSharedLayoutType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IPrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig.getViewsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> aih_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page.VIEW_COMPONENT_RULE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.SPECTATOR_MODE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.PlayerEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page._HitDirectionComponentsConfig - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.CROSSHAIR_VIEW_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.page._HitDirectionComponentsConfig (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setComponentsVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_getComponentsVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_toggleCtrlPressFlagS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setArtyShotIndicatorFlagS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_onPostmortemActiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_togglePiercingPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_createRoleDescriptionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_setComponentsVisibilityWithFadeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_isComponentVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.BattlePageMeta.as_checkDAAPIS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattlePageMeta.BattlePageMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onPostMortemReload (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__isOptionalComponentVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onDestroyTimerFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleRadialMenuCmd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onBattleLoadingStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowExternals (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._toggleGuiVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onAvatarCtrlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._stopBattleSession (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamCtrlModeActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._processHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleDeathCamHiddenEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStatsPersonalReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._addDefaultHitDirectionController (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._hasBattleMessenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._reloadPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamSimulationStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setupLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleLobbyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__destroyTimersListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onBattleLoadingFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onKillCamStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setComponentsVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideExternals (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onKillCamSimulationFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._setComponentsVisibilityWithFade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleHelpEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage.reload (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleToggleFullStatsQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleCalloutDisplayEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onSettingsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleDeathCamSpectatorModeEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._changeCtrlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__toggleDebugPiercingPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage.isGuiVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__setArtyShotIndicatorFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage.hideEverythingButTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._processCallout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._canShowPostmortemTips (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._startBattleSession (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage.restoreFromPrebattleHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleShowCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._handleGUIToggled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleHideCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._onDestroyTimerStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage.setComponentsVisibilityWithFade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__handleBattleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.SharedPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.SharedPage._SharedPage__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page._ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.indicators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.page.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.page - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.crosshair (Runtime module namespace reference)