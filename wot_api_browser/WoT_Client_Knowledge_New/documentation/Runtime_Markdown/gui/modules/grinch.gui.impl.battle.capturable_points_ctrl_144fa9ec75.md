# grinch.gui.impl.battle.capturable_points_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.impl.battle.capturable_points_ctrl
- **Objects:** 96
- **Updated:** 2026-12-02 11:00:26

## Objects

### grinch.gui.impl.battle.capturable_points_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/battle/capturable_points_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BaseNameEnum", 
    "BigWorld", 
    "CAPTURABLE_POINT_NAME_MAP", 
    "Callable", 
    "CapturablePointEvent", 
    "CapturablePointNames", 
    "CapturablePointsCtrl", 
    "EVENT_BUS_SCOPE", 
    "EventPriority", 
    "EventsHandler", 
    "GRINCH_INVADER_COMPONENT", 
    "GrinchBaseCaptureModel", 
    "IBattleSessionProvider", 
    "List", 
    "Optional", 
    "TEAM_TO_TEAM_COLOR_ENUM_MAP", 
    "TYPE_CHECKING", 
    "TeamColorEnum", 
    "Teams", 
    "Tuple", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_eventBus", 
    "getCapturablePointTransform", 
    "logger", 
    "logging"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.BaseNameEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "A", 
    "B", 
    "C", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.BaseNameEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.BaseNameEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Python API and Object Model

### grinch.gui.impl.battle.capturable_points_ctrl.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.Callable"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Python API and Object Model

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CAPTURABLE_POINT_UPDATE", 
    "INIT_CAPTURABLE_POINT", 
    "UPDATE_REQUEST"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CAPTURABLE_POINT_A", 
    "CAPTURABLE_POINT_B", 
    "CAPTURABLE_POINT_C"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_getListeners", 
    "_initCapturablePointMarker", 
    "_sessionProvider", 
    "capturablePointsArray", 
    "dispose", 
    "fillCapturablePointsArray", 
    "getCapturablePointModel", 
    "initCapturablePoint", 
    "updateCapturablePointModel", 
    "updateMarkersCounter", 
    "updateProgressBar"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl._initCapturablePointMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.capturablePointsArray

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.fillCapturablePointsArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.getCapturablePointModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capturablePointName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.initCapturablePoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateCapturablePointModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateMarkersCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateProgressBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.capturable_points_ctrl.EventPriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "VERY_LOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.capturable_points_ctrl.GRINCH_INVADER_COMPONENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GrinchInvaderComponent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getActivePlayers", 
    "getCapturePercentage", 
    "getCapturingTeamColor", 
    "getEstSecondsLeft", 
    "getIsContestedByEnemy", 
    "getIsContestedByTurret", 
    "getMarkerType", 
    "getName", 
    "getOwnerTeamColor", 
    "marker", 
    "setActivePlayers", 
    "setCapturePercentage", 
    "setCapturingTeamColor", 
    "setEstSecondsLeft", 
    "setIsContestedByEnemy", 
    "setIsContestedByTurret", 
    "setName", 
    "setOwnerTeamColor"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getActivePlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getCapturePercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getCapturingTeamColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getEstSecondsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getIsContestedByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getIsContestedByTurret

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getOwnerTeamColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.marker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setActivePlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setCapturePercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setCapturingTeamColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setEstSecondsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setIsContestedByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setIsContestedByTurret

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setOwnerTeamColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.capturable_points_ctrl.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.List"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.TeamColorEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BLUE", 
    "MAGENTA", 
    "NEUTRAL", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.TeamColorEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.TeamColorEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.Teams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BOTS", 
    "CYAN", 
    "MGNT", 
    "NONE", 
    "YELL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.Teams._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.Teams"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.battle.capturable_points_ctrl.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.capturable_points_ctrl.Tuple"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.getCapturablePointTransform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.capturable_points_ctrl.logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

## Relationships

- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getRestrictions (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getCallbacks (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._unsubscribe (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._subscribe (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.EventsHandler._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.initCapturablePoint (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl._initCapturablePointMarker (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.capturablePointsArray (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateMarkersCounter (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateCapturablePointModel (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.getCapturablePointModel (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.updateProgressBar (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointsCtrl.fillCapturablePointsArray (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.List - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.List._gorg (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.TeamColorEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.TeamColorEnum - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.TeamColorEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.Teams - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.Teams - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.Teams._member_type_ (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setActivePlayers (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getActivePlayers (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setName (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setIsContestedByEnemy (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getIsContestedByTurret (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setCapturePercentage (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.marker (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setEstSecondsLeft (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getIsContestedByEnemy (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getCapturingTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setOwnerTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getOwnerTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getName (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getEstSecondsLeft (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getMarkerType (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setIsContestedByTurret (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.setCapturingTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.GrinchBaseCaptureModel.getCapturePercentage (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.EventPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- grinch.gui.impl.battle.capturable_points_ctrl.BaseNameEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.BaseNameEnum - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.BaseNameEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.impl.battle.capturable_points_ctrl.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.Tuple - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.Tuple._gorg (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.Callable - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.Callable._gorg (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.capturable_points_ctrl.CapturablePointEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.capturable_points_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.impl.battle.capturable_points_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.impl.battle.capturable_points_ctrl.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)