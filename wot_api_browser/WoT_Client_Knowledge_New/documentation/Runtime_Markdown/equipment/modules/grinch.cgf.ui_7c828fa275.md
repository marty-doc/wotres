# grinch.cgf.ui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.ui
- **Objects:** 117
- **Updated:** 2026-12-02 11:00:13

## Objects

### grinch.cgf.ui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/ui.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "AbilityEvent", 
    "AreaMarker", 
    "BigWorld", 
    "CGF", 
    "CapturablePointEvent", 
    "ComponentBitMask", 
    "ComponentProperty", 
    "DynamicAreaMarker", 
    "DynamicMinimapMarkerComponent", 
    "EVENT_BUS_SCOPE", 
    "EventPriority", 
    "GrinchCapturableMinimapMarker", 
    "GrinchCapturablePointComponent", 
    "GrinchDartStunMarker", 
    "GrinchDeployMarker", 
    "GrinchHomebaseMarker", 
    "GrinchHudCapturablePointSystem", 
    "GrinchHudDeployMarkerSystem", 
    "GrinchHudHomebaseMarkerSystem", 
    "GrinchHudMarkerSystem", 
    "GrinchHudMinimapSystem", 
    "GrinchHudRageUndeadMarkerSystem", 
    "GrinchMinimapMarker", 
    "GrinchOwnershipState", 
    "GrinchRageUndeadMarker", 
    "GrinchSonarMarker", 
    "HomebaseComponent", 
    "HomebaseMarkerEvent", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "Math", 
    "MinimapMarkerComponent", 
    "NULL_ENTITY_ID", 
    "RageAbilityEvent", 
    "StaticAreaMarker", 
    "StaticMinimapMarkerComponent", 
    "TurretDeployEvent", 
    "_BASE_TURRET_VEHICLE_NAME", 
    "_GrinchMarkerBase", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "getHomebaseMarkerTransform", 
    "getVehicleFromGO", 
    "logging", 
    "math_utils", 
    "registerComponent", 
    "weakref"
  ]
}

### grinch.cgf.ui.AbilityEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DART_STUN_MARK", 
    "SONAR_MARK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers

### grinch.cgf.ui.AreaMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "areaRadius", 
    "disappearingRadius", 
    "getDistanceToArea", 
    "reverseDisappearing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.AreaMarker.areaRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.AreaMarker"
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.AreaMarker.disappearingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.AreaMarker"
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.AreaMarker.getDistanceToArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observableVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.AreaMarker"
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.AreaMarker.reverseDisappearing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.AreaMarker"
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.CapturablePointEvent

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

**Additional Topics:** Events and Handlers

### grinch.cgf.ui.ComponentBitMask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANIM_SEQUENCE_MARKER", 
    "DIRECTION_INDICATOR", 
    "FULLSCREEN_MAP_MARKER", 
    "LIST", 
    "MARKER_2D", 
    "MINIMAP_MARKER", 
    "NONE", 
    "TERRAIN_MARKER"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.ui.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.ui.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.DynamicAreaMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "COMPONENT_CLASS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.DynamicMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_setupMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, User Interface

### grinch.cgf.ui.DynamicMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.DynamicMinimapMarkerComponent"
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, User Interface

### grinch.cgf.ui.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers

### grinch.cgf.ui.EventPriority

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

**Additional Topics:** Events and Handlers

### grinch.cgf.ui.GrinchCapturableMinimapMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "editorTitle", 
    "onUpdated"
  ], 
  "bases": [
    "grinch.cgf.ui.GrinchMinimapMarker"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.GrinchCapturableMinimapMarker.onUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturableMinimapMarker"
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.GrinchCapturablePointComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_onUpdateRequested", 
    "_sendEvent", 
    "calculateEstTimeLeft", 
    "calculatePercentage", 
    "calculatePointsPerSecond", 
    "capturablePointName", 
    "editorTitle", 
    "maxPoints", 
    "onDestroy", 
    "pointsForInvader", 
    "rollbackPoints", 
    "set_capturablePointOwnerTeam", 
    "set_currentPoints", 
    "set_invadersCount", 
    "set_invadingTeam", 
    "set_isContested", 
    "set_ownershipState", 
    "trigger"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent._onUpdateRequested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### grinch.cgf.ui.GrinchCapturablePointComponent._sendEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.calculateEstTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.calculatePercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.calculatePointsPerSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.set_capturablePointOwnerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.set_currentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.set_invadersCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.set_invadingTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.set_isContested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.set_ownershipState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchCapturablePointComponent.trigger

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.GrinchDartStunMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "grinch.cgf.ui._GrinchMarkerBase"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.GrinchDeployMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "source"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.GrinchHomebaseMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.GrinchHudCapturablePointSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CapturablePointActivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.ui.GrinchHudCapturablePointSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudCapturablePointSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.ui.GrinchHudDeployMarkerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DeployMarkerActivated", 
    "DeployMarkerIterate", 
    "DeployMarkerRemoved", 
    "Reactions", 
    "_GrinchHudDeployMarkerSystem__sendDeployTimeLeft", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudDeployMarkerSystem._GrinchHudDeployMarkerSystem__sendDeployTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleID, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudDeployMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudDeployMarkerSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudDeployMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudDeployMarkerSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudDeployMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudHomebaseMarkerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HomebaseAccess", 
    "HomebaseMarkerActivated", 
    "Reactions", 
    "_GrinchHudHomebaseMarkerSystem__onAddedHomebaseMarker", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudHomebaseMarkerSystem._GrinchHudHomebaseMarkerSystem__onAddedHomebaseMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudHomebaseMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudHomebaseMarkerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudHomebaseMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudMarkerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DartStunMarkerActivated", 
    "DartStunMarkerRemoved", 
    "Reactions", 
    "SonarMarkerActivated", 
    "SonarMarkerRemoved", 
    "_checkAndHide", 
    "_checkAndShow", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudMarkerSystem._checkAndHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, abilityEvtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudMarkerSystem._checkAndShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, marker, abilityEvtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudMarkerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudMinimapSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CapturableMarkerActivated", 
    "CapturableMarkerDeactivated", 
    "CapturableMarkerRemoved", 
    "MarkerActivated", 
    "MarkerDeactivated", 
    "MarkerRemoved", 
    "Reactions", 
    "_GrinchHudMinimapSystem__detachCapturableMarker", 
    "_GrinchHudMinimapSystem__guiSessionProvider", 
    "addMinimapMarker", 
    "removeMinimapMarker", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudMinimapSystem._GrinchHudMinimapSystem__detachCapturableMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudMinimapSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudMinimapSystem.addMinimapMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudMinimapSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudMinimapSystem.removeMinimapMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudMinimapSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudMinimapSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudMinimapSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Reactions", 
    "UndeadMarkerActivated", 
    "UndeadMarkerRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.ui.GrinchMinimapMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "areaRadius", 
    "category", 
    "container", 
    "disappearanceRadius", 
    "domain", 
    "editorTitle", 
    "offset", 
    "onlyTranslation", 
    "reverseDisappearing", 
    "symbol", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.GrinchOwnershipState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CAPTURED", 
    "NEUTRAL", 
    "READY_FOR_RECAPTURING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.cgf.ui.GrinchOwnershipState._member_type_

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
  "owner_class": "grinch.cgf.ui.GrinchOwnershipState"
}

**Additional Topics:** Localization and Text

### grinch.cgf.ui.GrinchRageUndeadMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.GrinchSonarMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "grinch.cgf.ui._GrinchMarkerBase"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.HomebaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.ui.HomebaseMarkerEvent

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

**Additional Topics:** Events and Handlers, Battle Interface and HUD

### grinch.cgf.ui.IBattleSessionProvider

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

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### grinch.cgf.ui.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### grinch.cgf.ui.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### grinch.cgf.ui.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### grinch.cgf.ui.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### grinch.cgf.ui.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### grinch.cgf.ui.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### grinch.cgf.ui.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### grinch.cgf.ui.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### grinch.cgf.ui.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### grinch.cgf.ui.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.cgf.ui.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### grinch.cgf.ui.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.cgf.ui.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.cgf.ui.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### grinch.cgf.ui.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.cgf.ui.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### grinch.cgf.ui.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.cgf.ui.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### grinch.cgf.ui.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### grinch.cgf.ui.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### grinch.cgf.ui.MinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, User Interface

### grinch.cgf.ui.MinimapMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.MinimapMarkerComponent"
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, User Interface

### grinch.cgf.ui.NULL_ENTITY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### grinch.cgf.ui.RageAbilityEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "VEHICLE_STATUS_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers

### grinch.cgf.ui.StaticAreaMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "COMPONENT_CLASS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.StaticMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_setupMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, User Interface

### grinch.cgf.ui.StaticMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui.StaticMinimapMarkerComponent"
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, User Interface

### grinch.cgf.ui.TurretDeployEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "TURRET_DEPLOY_TIME_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, Turrets and Guns

### grinch.cgf.ui._BASE_TURRET_VEHICLE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

germany:G00_Pillbox_grinch_big_bot

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Turrets and Guns, Vehicles

### grinch.cgf.ui._GrinchMarkerBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui._logger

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

**Additional Topics:** Logging and Diagnostics

### grinch.cgf.ui.getHomebaseMarkerTransform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (team)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Interface and HUD

### grinch.cgf.ui.getVehicleFromGO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### grinch.cgf.ui.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch.cgf.ui.ComponentBitMask - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- grinch.cgf.ui.DynamicAreaMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker (Runtime class __bases__)
- grinch.cgf.ui.RageAbilityEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.cgf.ui.DynamicMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- grinch.cgf.ui.DynamicMinimapMarkerComponent - **DECLARES_METHOD** -> grinch.cgf.ui.DynamicMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMinimapSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudMinimapSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudMinimapSystem.addMinimapMarker (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMinimapSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudMinimapSystem.update (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMinimapSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudMinimapSystem._GrinchHudMinimapSystem__detachCapturableMarker (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMinimapSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudMinimapSystem.removeMinimapMarker (Runtime class dictionary)
- grinch.cgf.ui.AreaMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase (Runtime class __bases__)
- grinch.cgf.ui.AreaMarker - **DECLARES_PROPERTY** -> grinch.cgf.ui.AreaMarker.disappearingRadius (Runtime property descriptor)
- grinch.cgf.ui.AreaMarker - **DECLARES_PROPERTY** -> grinch.cgf.ui.AreaMarker.areaRadius (Runtime property descriptor)
- grinch.cgf.ui.AreaMarker - **DECLARES_PROPERTY** -> grinch.cgf.ui.AreaMarker.reverseDisappearing (Runtime property descriptor)
- grinch.cgf.ui.AreaMarker - **DECLARES_METHOD** -> grinch.cgf.ui.AreaMarker.getDistanceToArea (Runtime class dictionary)
- grinch.cgf.ui.GrinchHomebaseMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem.update (Runtime class dictionary)
- grinch.cgf.ui - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.ui.GrinchHudMarkerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudMarkerSystem._checkAndHide (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudMarkerSystem._checkAndShow (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudMarkerSystem.update (Runtime class dictionary)
- grinch.cgf.ui - **IMPORTS** -> Math (Runtime module namespace reference)
- grinch.cgf.ui.GrinchDartStunMarker - **INHERITS** -> grinch.cgf.ui._GrinchMarkerBase (Runtime class __bases__)
- grinch.cgf.ui.GrinchDeployMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.cgf.ui.AbilityEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.cgf.ui.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.ui.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.ui.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.ui.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.ui.ComponentProperty - **DECLARES_METHOD** -> grinch.cgf.ui.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.ui.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.ui.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.ui.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.ui.ComponentProperty.metadata (Runtime property descriptor)
- grinch.cgf.ui.GrinchHudHomebaseMarkerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudHomebaseMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudHomebaseMarkerSystem._GrinchHudHomebaseMarkerSystem__onAddedHomebaseMarker (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudHomebaseMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudHomebaseMarkerSystem.update (Runtime class dictionary)
- grinch.cgf.ui.GrinchMinimapMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturableMinimapMarker - **INHERITS** -> grinch.cgf.ui.GrinchMinimapMarker (Runtime class __bases__)
- grinch.cgf.ui.GrinchCapturableMinimapMarker - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturableMinimapMarker.onUpdated (Runtime class dictionary)
- grinch.cgf.ui - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- grinch.cgf.ui.EventPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.ui.GrinchHudCapturablePointSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudCapturablePointSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudCapturablePointSystem.update (Runtime class dictionary)
- grinch.cgf.ui.GrinchRageUndeadMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.GrinchOwnershipState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch.cgf.ui.GrinchOwnershipState - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchOwnershipState._member_type_ (Runtime class dictionary)
- grinch.cgf.ui.TurretDeployEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.cgf.ui.HomebaseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.HomebaseMarkerEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.cgf.ui - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.cgf.ui.GrinchCapturablePointComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- grinch.cgf.ui.GrinchCapturablePointComponent - **INHERITS** -> GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr (Runtime class __bases__)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.set_invadersCount (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.set_currentPoints (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent._onUpdateRequested (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.calculatePointsPerSecond (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.set_ownershipState (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent._sendEvent (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.set_isContested (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.onDestroy (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.trigger (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.set_invadingTeam (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.set_capturablePointOwnerTeam (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.calculatePercentage (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchCapturablePointComponent.calculateEstTimeLeft (Runtime class dictionary)
- grinch.cgf.ui - **IMPORTS** -> math_utils (Runtime module namespace reference)
- grinch.cgf.ui - **IMPORTS** -> weakref (Runtime module namespace reference)
- grinch.cgf.ui.GrinchHudDeployMarkerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudDeployMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudDeployMarkerSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudDeployMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudDeployMarkerSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudDeployMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.ui.GrinchHudDeployMarkerSystem._GrinchHudDeployMarkerSystem__sendDeployTimeLeft (Runtime class dictionary)
- grinch.cgf.ui.StaticMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- grinch.cgf.ui.StaticMinimapMarkerComponent - **DECLARES_METHOD** -> grinch.cgf.ui.StaticMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- grinch.cgf.ui.CapturablePointEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.cgf.ui.GrinchSonarMarker - **INHERITS** -> grinch.cgf.ui._GrinchMarkerBase (Runtime class __bases__)
- grinch.cgf.ui.StaticAreaMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker (Runtime class __bases__)
- grinch.cgf.ui._GrinchMarkerBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.MinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- grinch.cgf.ui.MinimapMarkerComponent - **DECLARES_PROPERTY** -> grinch.cgf.ui.MinimapMarkerComponent.maskType (Runtime property descriptor)