# grinch.gui.impl.battle.grinch_hud_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.impl.battle.grinch_hud_view
- **Objects:** 316
- **Updated:** 2026-12-02 11:00:26

## Objects

### grinch.gui.impl.battle.grinch_hud_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "AbilitiesPanelCtrl", 
    "AnnouncementIconEnum", 
    "BigWorld", 
    "BotOwnershipEvent", 
    "CAPTURABLE_BASE_MAP_GEOMETRY_ID", 
    "CapturablePointsCtrl", 
    "DamageIndicatorTypeEnum", 
    "EVENT_BUS_SCOPE", 
    "EventPriority", 
    "GUI", 
    "GrinchDamageIndicatorModel", 
    "GrinchHitDamagePull", 
    "GrinchHudView", 
    "GrinchHudViewModel", 
    "GrinchMarkerModel", 
    "HomebaseMarkerEvent", 
    "IBattleSessionProvider", 
    "MISSILE_ABILITY_EQUIPMENT_ID", 
    "MethodsRules", 
    "MissileHudCtrl", 
    "PLAYER_TEAMS", 
    "PlayersPanelCtrl", 
    "R", 
    "StackableEquipmentUpdateEvent", 
    "TYPE_CHECKING", 
    "TankPanelCtrl", 
    "TeamScoreModel", 
    "Teams", 
    "VEHICLE_VIEW_STATE", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_generateTeamGuiOrder", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "fillBoolsArray", 
    "fillIntsArray", 
    "g_playerEvents", 
    "getHomebaseMarkerTransform", 
    "getMarkerTypeModelData", 
    "getScoreComponent", 
    "getTeamColorModelData", 
    "logging", 
    "replace_none_kwargs", 
    "splitVehiclePresentPoints", 
    "time", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_getAmmoIdx", 
    "_getEquipmentIdx", 
    "_getEvents", 
    "_getKeyString", 
    "_initModel", 
    "_onClearEquipmentTimers", 
    "_onEquipmentAdded", 
    "_onEquipmentUpdated", 
    "_onGunReloadTimeSet", 
    "_onMappingChanged", 
    "_onShellsAdded", 
    "_updateAbilityModel", 
    "dispose", 
    "sessionProvider", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getAmmoIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getEquipmentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getKeyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._initModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onClearEquipmentTimers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onEquipmentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onGunReloadTimeSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, state, skipAutoLoader)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onMappingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onShellsAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, descriptor, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._updateAbilityModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, updateFunc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AnnouncementIconEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BASECAPTUREDA", 
    "BASECAPTUREDB", 
    "BASECAPTUREDC", 
    "BASES", 
    "BIGGIFT", 
    "FIRST", 
    "GIFT", 
    "NONE", 
    "SECOND", 
    "SOMEONEISCAPTURING", 
    "THIRD", 
    "YOUARECAPTURING", 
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

### grinch.gui.impl.battle.grinch_hud_view.AnnouncementIconEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AnnouncementIconEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.BotOwnershipEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "OWNERSHIP_STATE_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.grinch_hud_view.CAPTURABLE_BASE_MAP_GEOMETRY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2028

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl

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

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl._initCapturablePointMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.capturablePointsArray

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.fillCapturablePointsArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.getCapturablePointModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capturablePointName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.initCapturablePoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateCapturablePointModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateMarkersCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateProgressBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.DamageIndicatorTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NONE", 
    "PENETRATION", 
    "RICOCHET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.DamageIndicatorTypeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.DamageIndicatorTypeEnum"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.EVENT_BUS_SCOPE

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

### grinch.gui.impl.battle.grinch_hud_view.EventPriority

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

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getAngle", 
    "getType", 
    "setAngle", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.getAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.setAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_MAX_INDICATORS", 
    "maxIndicators"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull.maxIndicators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_GrinchHudView__abilitiesPanelCtrl", 
    "_GrinchHudView__capturablePointsCtrl", 
    "_GrinchHudView__initDamageIndicatorModel", 
    "_GrinchHudView__initHomebaseMarkerModel", 
    "_GrinchHudView__initTeamScoreModel", 
    "_GrinchHudView__missileHudCtrl", 
    "_GrinchHudView__onTeamPresentsPointsUpdated", 
    "_GrinchHudView__onTeamScoreUpdated", 
    "_GrinchHudView__onVehiclePointsUpdated", 
    "_GrinchHudView__onVehicleStateUpdated", 
    "_GrinchHudView__playersPanelCtrl", 
    "_GrinchHudView__setArenaPeriodPanelState", 
    "_GrinchHudView__setup", 
    "_GrinchHudView__tankPanelCtrl", 
    "_GrinchHudView__teamGuiOrder", 
    "_GrinchHudView__teamSortKey", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_hasCapturableBases", 
    "_onArenaPeriodChange", 
    "_onHomebaseMarkerEvent", 
    "_onLoading", 
    "_onTurretDeployEvent", 
    "_onTurretStacksUpdatedEvent", 
    "_updateHint", 
    "addHitDirection", 
    "arenaLoadCompleted", 
    "haveMissileEquipment", 
    "hideHint", 
    "hideHitDirection", 
    "sessionProvider", 
    "showHint", 
    "updateMarkersCounter", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initDamageIndicatorModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initHomebaseMarkerModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initTeamScoreModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onTeamPresentsPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentsDelivered, presentsLost, presentsOnBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onTeamScoreUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, score)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onVehiclePointsUpdated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__setArenaPeriodPanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__teamSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._hasCapturableBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaPeriod, _, __, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onHomebaseMarkerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onTurretDeployEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onTurretStacksUpdatedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._updateHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, subtext, hasBanner, countdown, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, attackerMatrix, isPenetration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.haveMissileEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.hideHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.showHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, subtext, hasBanner, showCountdown, countdown, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.updateMarkersCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "_initialize", 
    "allies", 
    "enemies1", 
    "enemies2", 
    "getAbilities", 
    "getAbilitiesType", 
    "getAlliesType", 
    "getAnnouncementCountdownTargetTime", 
    "getAnnouncementHeading", 
    "getAnnouncementHeadingAbove", 
    "getAnnouncementIcon", 
    "getBaseMarkers", 
    "getBaseMarkersType", 
    "getBasesCapturing", 
    "getBasesCapturingType", 
    "getCarryingBigItems", 
    "getCarryingItems", 
    "getCarryingPresents", 
    "getCarryingPresentsType", 
    "getDamageIndicators", 
    "getDamageIndicatorsType", 
    "getDeployedTurrets", 
    "getEnemies1Type", 
    "getEnemies2Type", 
    "getHasHeadingBanner", 
    "getIsAnnouncementVisible", 
    "getIsGameStarting", 
    "getIsRespawning", 
    "getItemsLimit", 
    "getMissileHudType", 
    "getScoreLimit", 
    "getShowCapturingBaseIndex", 
    "getTankPanelType", 
    "getTeamScore", 
    "getTeamScoreType", 
    "getTurretLimit", 
    "getTurretStackReloadTime", 
    "getTurretStackReloadTimeLeft", 
    "getTurretsAvailable", 
    "getUpdateMarkersCounterType", 
    "missileHud", 
    "onMockUpdate", 
    "setAbilities", 
    "setAnnouncementCountdownTargetTime", 
    "setAnnouncementHeading", 
    "setAnnouncementHeadingAbove", 
    "setAnnouncementIcon", 
    "setBaseMarkers", 
    "setBasesCapturing", 
    "setCarryingBigItems", 
    "setCarryingItems", 
    "setCarryingPresents", 
    "setDamageIndicators", 
    "setDeployedTurrets", 
    "setHasHeadingBanner", 
    "setIsAnnouncementVisible", 
    "setIsGameStarting", 
    "setIsRespawning", 
    "setItemsLimit", 
    "setScoreLimit", 
    "setShowCapturingBaseIndex", 
    "setTeamScore", 
    "setTurretLimit", 
    "setTurretStackReloadTime", 
    "setTurretStackReloadTimeLeft", 
    "setTurretsAvailable", 
    "tankPanel", 
    "updateMarkersCounter"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.allies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.enemies1

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.enemies2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAbilities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAbilitiesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAlliesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementCountdownTargetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementHeading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementHeadingAbove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBaseMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBaseMarkersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBasesCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBasesCapturingType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingBigItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingPresents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingPresentsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDamageIndicators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDamageIndicatorsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDeployedTurrets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getEnemies1Type

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getEnemies2Type

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getHasHeadingBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsAnnouncementVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsGameStarting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsRespawning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getItemsLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getMissileHudType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getScoreLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getShowCapturingBaseIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTankPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTeamScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTeamScoreType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretStackReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretStackReloadTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getUpdateMarkersCounterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.missileHud

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAbilities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementCountdownTargetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementHeading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementHeadingAbove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setBaseMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setBasesCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingBigItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingPresents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setDamageIndicators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setDeployedTurrets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setHasHeadingBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsAnnouncementVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsGameStarting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsRespawning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setItemsLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setScoreLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setShowCapturingBaseIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTeamScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretStackReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretStackReloadTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.tankPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.updateMarkersCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getAngle", 
    "getDistance", 
    "getIsEnemy", 
    "getIsVisible", 
    "getPosx", 
    "getPosy", 
    "getScale", 
    "getScore", 
    "getTeam", 
    "getType", 
    "setAngle", 
    "setDistance", 
    "setIsEnemy", 
    "setIsVisible", 
    "setPosx", 
    "setPosy", 
    "setScale", 
    "setScore", 
    "setTeam", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getIsEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getPosx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getPosy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setIsEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setPosx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setPosy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.HomebaseMarkerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HOMEBASE_MARKER_UPDATE"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider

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

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.MISSILE_ABILITY_EQUIPMENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22011

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.delay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName, notification, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Timers and Scheduling

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.delayable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Timers and Scheduling

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.isDelayerProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.isSkipable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.processDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.skip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.skipListenerNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Social Features and Communication

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_disableLostMarker", 
    "_getEvents", 
    "_initEvents", 
    "_initMissileModel", 
    "_onEquipmentUpdated", 
    "_onTargetAcquired", 
    "_onTargetAcquiring", 
    "_onTargetLost", 
    "_onVehicleStateUpdated", 
    "_resetModels", 
    "_sessionProvider", 
    "dispose", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._disableLostMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._initMissileModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stage, prevStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetAcquired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetAcquiring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID, lockTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._resetModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_PlayersPanelCtrl__createPlayerModel", 
    "_PlayersPanelCtrl__getTeamPropName", 
    "_PlayersPanelCtrl__init", 
    "_PlayersPanelCtrl__onVehiclePointsUpdated", 
    "_PlayersPanelCtrl__onVehiclesTotalScoreUpdated", 
    "_PlayersPanelCtrl__updateAllTeams", 
    "_PlayersPanelCtrl__updateByDict", 
    "_PlayersPanelCtrl__updateByVoSet", 
    "_PlayersPanelCtrl__updateModelWithPlayers", 
    "_PlayersPanelCtrl__updateTeam", 
    "_PlayersPanelCtrl__updateTeamInfo", 
    "addVehicleInfo", 
    "dispose", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "sessionProvider", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__createPlayerModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, playerVehicleID, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__getTeamPropName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclePointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclesTotalScoreUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateAllTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateByDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateByVoSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateModelWithPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, propName, playerModels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateTeamInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### grinch.gui.impl.battle.grinch_hud_view.StackableEquipmentUpdateEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "STACKABLE_EQUIPMENT_UPDATED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers

### grinch.gui.impl.battle.grinch_hud_view.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_TankPanelCtrl__onEquipmentUpdated", 
    "_TankPanelCtrl__onRageVehicleStatusUpdate", 
    "_TankPanelCtrl__onVehicleStateUpdated", 
    "_TankPanelCtrl__updateMaxHealth", 
    "_TankPanelCtrl__vehicleRespawnHandler", 
    "_getListeners", 
    "_sessionProvider", 
    "_updateDeviceState", 
    "_updateHealth", 
    "_updateHealthFromServer", 
    "_updateSpeed", 
    "dispose", 
    "updateVehicleParams", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onRageVehicleStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__updateMaxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__vehicleRespawnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateDeviceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

**Additional Topics:** Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateHealthFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.updateVehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

**Additional Topics:** Vehicles

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getDeliveredPresents", 
    "getDeliveredPresentsType", 
    "getPresentsOnBase", 
    "getPresentsOnBaseType", 
    "getPresentsUpdateCounter", 
    "getScore", 
    "getScoreLimit", 
    "getTakenPresents", 
    "getTakenPresentsType", 
    "getTeam", 
    "getTeamColor", 
    "setDeliveredPresents", 
    "setPresentsOnBase", 
    "setPresentsUpdateCounter", 
    "setScore", 
    "setScoreLimit", 
    "setTakenPresents", 
    "setTeam", 
    "setTeamColor"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getDeliveredPresents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getDeliveredPresentsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsOnBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsOnBaseType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsUpdateCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getScoreLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTakenPresents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTakenPresentsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTeamColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setDeliveredPresents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setPresentsOnBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setPresentsUpdateCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setScoreLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTakenPresents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTeamColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.Teams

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

### grinch.gui.impl.battle.grinch_hud_view.Teams._member_type_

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
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.Teams"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.battle.grinch_hud_view.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.grinch_hud_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_hud_view._generateTeamGuiOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view._logger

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

### grinch.gui.impl.battle.grinch_hud_view.fillBoolsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bools, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.fillIntsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (numbers, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.grinch_hud_view.getHomebaseMarkerTransform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (team)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.getMarkerTypeModelData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (team)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.grinch_hud_view.getScoreComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.impl.battle.grinch_hud_view.getTeamColorModelData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (team)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_hud_view.splitVehiclePresentPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (presents)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

## Relationships

- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onShellsAdded (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onEquipmentAdded (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onClearEquipmentTimers (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._initModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onMappingChanged (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getEquipmentIdx (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._updateAbilityModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getKeyString (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onGunReloadTimeSet (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getAmmoIdx (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view - **IMPORTS** -> GUI (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull.maxIndicators (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTakenPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setPresentsUpdateCounter (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTakenPresentsType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getDeliveredPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTeam (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTeam (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsUpdateCounter (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsOnBase (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setDeliveredPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setPresentsOnBase (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getScoreLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTakenPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setScoreLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getDeliveredPresentsType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsOnBaseType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MethodsRules.delayable (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MethodsRules.delay (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MethodsRules.isSkipable (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MethodsRules.skip (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MethodsRules.clear (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MethodsRules.skipListenerNotification (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MethodsRules.processDelayer (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateHealthFromServer (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onRageVehicleStatusUpdate (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.updateVehicleParams (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateHealth (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__updateMaxHealth (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__vehicleRespawnHandler (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateSpeed (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateDeviceState (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.initCapturablePoint (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl._initCapturablePointMarker (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.capturablePointsArray (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateMarkersCounter (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateCapturablePointModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.getCapturablePointModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateProgressBar (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.fillCapturablePointsArray (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setIsEnemy (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setAngle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setDistance (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setScale (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setIsVisible (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setTeam (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getTeam (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getScale (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getIsEnemy (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getAngle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setPosy (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setPosx (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getDistance (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getPosy (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getPosx (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getIsVisible (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.BotOwnershipEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._initEvents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetLost (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetAcquired (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetAcquiring (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._initMissileModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._disableLostMarker (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._resetModels (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateModelWithPlayers (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.invalidateVehicleStatus (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.invalidateArenaInfo (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__createPlayerModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateTeam (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclesTotalScoreUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.addVehicleInfo (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateByVoSet (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__init (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateByDict (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.updateVehiclesInfo (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateAllTeams (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateTeamInfo (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__getTeamPropName (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.getAngle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.setAngle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.getType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.setType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBaseMarkers (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsGameStarting (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsGameStarting (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBaseMarkersType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsAnnouncementVisible (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setDamageIndicators (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingPresentsType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingItems (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getItemsLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementHeadingAbove (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretsAvailable (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.updateMarkersCounter (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTeamScoreType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAlliesType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementIcon (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementHeading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsRespawning (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setHasHeadingBanner (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDamageIndicatorsType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretStackReloadTimeLeft (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setDeployedTurrets (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementHeadingAbove (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTeamScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretsAvailable (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setShowCapturingBaseIndex (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretStackReloadTime (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTankPanelType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAbilities (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretStackReloadTimeLeft (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setScoreLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDeployedTurrets (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretStackReloadTime (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementCountdownTargetTime (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getUpdateMarkersCounterType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAbilitiesType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setItemsLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTeamScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setBasesCapturing (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setBaseMarkers (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getEnemies1Type (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingBigItems (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getHasHeadingBanner (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingBigItems (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementIcon (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getScoreLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDamageIndicators (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBasesCapturingType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.tankPanel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementCountdownTargetTime (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.missileHud (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.allies (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAbilities (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsAnnouncementVisible (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getMissileHudType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsRespawning (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.enemies1 (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.enemies2 (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBasesCapturing (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getEnemies2Type (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementHeading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingItems (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getShowCapturingBaseIndex (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl._finalize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createPopOver (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl._onLoading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createToolTip (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.StackableEquipmentUpdateEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.ViewFlags - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewFlags.getViewType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AnnouncementIconEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.AnnouncementIconEnum - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.AnnouncementIconEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.Teams - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.Teams - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.Teams._member_type_ (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.ViewSettings.layoutID (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.ViewSettings.clear (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.ViewSettings.flags (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.ViewSettings.proxy (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.ViewSettings.model (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__setup (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.arenaLoadCompleted (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__teamSortKey (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._hasCapturableBases (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onHomebaseMarkerEvent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.updateMarkersCounter (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initHomebaseMarkerModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._finalize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.showHint (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initTeamScoreModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.haveMissileEquipment (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onTeamPresentsPointsUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initDamageIndicatorModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onTurretStacksUpdatedEvent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onArenaPeriodChange (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onLoading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onTeamScoreUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.hideHint (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onTurretDeployEvent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._updateHint (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__setArenaPeriodPanelState (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.hideHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.EventPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view - **IMPORTS** -> weakref (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view.DamageIndicatorTypeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.DamageIndicatorTypeEnum - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_hud_view.DamageIndicatorTypeEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view - **IMPORTS** -> time (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- grinch.gui.impl.battle.grinch_hud_view.HomebaseMarkerEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)