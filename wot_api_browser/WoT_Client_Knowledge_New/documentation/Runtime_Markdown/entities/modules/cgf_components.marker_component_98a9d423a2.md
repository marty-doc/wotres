# cgf_components.marker_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.marker_component
- **Objects:** 131
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.marker_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/marker_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "AreaMarker", 
    "CGF", 
    "CombatMarker", 
    "CombatMarkerSystem", 
    "ComponentBitMask", 
    "ComponentProperty", 
    "EntitySync", 
    "Event", 
    "GFMarkersCreatorSystem", 
    "GamefaceMarkerComponent", 
    "IAppLoader", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "IS_CGF_DUMP", 
    "IS_CLIENT", 
    "LobbyFlashMarker", 
    "LobbyFlashMarkerVisibility", 
    "LobbyMarkersSystem", 
    "LobbyMarkersVisibilitySystem", 
    "Math", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "importlib", 
    "logging", 
    "math_utils", 
    "registerComponent", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.APP_NAME_SPACE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.AreaMarker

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

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.AreaMarker.areaRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.AreaMarker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.AreaMarker.disappearingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.AreaMarker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.AreaMarker.getDistanceToArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observableVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.AreaMarker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.AreaMarker.reverseDisappearing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.AreaMarker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.CombatMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "areaRadius", 
    "disappearanceRadius", 
    "distanceFieldColor", 
    "domain", 
    "editorTitle", 
    "group", 
    "offset", 
    "reverseDisappearing", 
    "shape"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.CombatMarkerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "MarkerActivated", 
    "MarkerDeactivated", 
    "Reactions", 
    "_CombatMarkerSystem__guiSessionProvider", 
    "onAddedMarker", 
    "onRemovedMarker", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.CombatMarkerSystem.onAddedMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combatMarker, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.CombatMarkerSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.CombatMarkerSystem.onRemovedMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combatMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.CombatMarkerSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.CombatMarkerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.CombatMarkerSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.ComponentBitMask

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

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.ComponentProperty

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

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.marker_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.marker_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.GFMarkersCreatorSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "MarkerActivated", 
    "MarkerDeactivated", 
    "Reactions", 
    "_GFMarkersCreatorSystem__gui", 
    "onMarkerAdded", 
    "onMarkerRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### cgf_components.marker_component.GFMarkersCreatorSystem.onMarkerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.GFMarkersCreatorSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### cgf_components.marker_component.GFMarkersCreatorSystem.onMarkerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.GFMarkersCreatorSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### cgf_components.marker_component.GFMarkersCreatorSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.GFMarkersCreatorSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### cgf_components.marker_component.GamefaceMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "viewKey", 
    "viewName", 
    "viewPath", 
    "visibleDistance", 
    "windowID"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.GamefaceMarkerComponent.viewKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.GamefaceMarkerComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.GamefaceMarkerComponent.viewName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.GamefaceMarkerComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.GamefaceMarkerComponent.viewPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.GamefaceMarkerComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, File System and Packages, Battle Interface and HUD

### cgf_components.marker_component.GamefaceMarkerComponent.visibleDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.GamefaceMarkerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.GamefaceMarkerComponent.windowID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.marker_component.GamefaceMarkerComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### cgf_components.marker_component.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### cgf_components.marker_component.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.marker_component.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### cgf_components.marker_component.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### cgf_components.marker_component.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### cgf_components.marker_component.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### cgf_components.marker_component.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.marker_component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.marker_component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.marker_component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.marker_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### cgf_components.marker_component.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.IS_CGF_DUMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.LobbyFlashMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "icon", 
    "textKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.LobbyFlashMarkerVisibility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "heroTankMarkerGO", 
    "mainTankMarkerGO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Detection and Visibility, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.LobbyMarkersSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EntitySyncAccess", 
    "MarkerActivated", 
    "MarkerDeactivated", 
    "Reactions", 
    "_LobbyMarkersSystem__appLoader", 
    "_LobbyMarkersSystem__getMarkerView", 
    "_LobbyMarkersSystem__getRootEntity", 
    "handleMarkerAdded", 
    "handleMarkerRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### cgf_components.marker_component.LobbyMarkersSystem._LobbyMarkersSystem__getMarkerView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD, Platform and System Integration

### cgf_components.marker_component.LobbyMarkersSystem._LobbyMarkersSystem__getRootEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, entitySyncAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersSystem"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.LobbyMarkersSystem.handleMarkerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, flashMarkerComponent, transformComponent, entitySyncAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### cgf_components.marker_component.LobbyMarkersSystem.handleMarkerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, entitySyncAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### cgf_components.marker_component.LobbyMarkersSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### cgf_components.marker_component.LobbyMarkersVisibilitySystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Reactions", 
    "VisibilityAccess", 
    "VisibilityActivated", 
    "VisibilityDeactivated", 
    "_LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank", 
    "_LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank", 
    "_LobbyMarkersVisibilitySystem__onHeroTankAction", 
    "handleVisibilityAdded", 
    "handleVisibilityRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (component, gameObjectManager)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (component, gameObjectManager)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__onHeroTankAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.LobbyMarkersVisibilitySystem.handleVisibilityAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, lobbyFlashMarkerVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.LobbyMarkersVisibilitySystem.handleVisibilityRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.LobbyMarkersVisibilitySystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.LobbyMarkersVisibilitySystem"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Battle Interface and HUD

### cgf_components.marker_component.VIEW_ALIAS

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

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD, Python API and Object Model

### cgf_components.marker_component.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD, Python API and Object Model

### cgf_components.marker_component.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.marker_component.WindowImpl"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component.WindowLayer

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

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

### cgf_components.marker_component._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Logging and Diagnostics

### cgf_components.marker_component.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD, Vehicles

### cgf_components.marker_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

## Relationships

- cgf_components.marker_component.APP_NAME_SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- cgf_components.marker_component.GFMarkersCreatorSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.marker_component.GFMarkersCreatorSystem - **DECLARES_METHOD** -> cgf_components.marker_component.GFMarkersCreatorSystem.onMarkerRemoved (Runtime class dictionary)
- cgf_components.marker_component.GFMarkersCreatorSystem - **DECLARES_METHOD** -> cgf_components.marker_component.GFMarkersCreatorSystem.update (Runtime class dictionary)
- cgf_components.marker_component.GFMarkersCreatorSystem - **DECLARES_METHOD** -> cgf_components.marker_component.GFMarkersCreatorSystem.onMarkerAdded (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.marker_component.LobbyMarkersSystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersSystem.update (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersSystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersSystem._LobbyMarkersSystem__getMarkerView (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersSystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersSystem.handleMarkerAdded (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersSystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersSystem._LobbyMarkersSystem__getRootEntity (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersSystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersSystem.handleMarkerRemoved (Runtime class dictionary)
- cgf_components.marker_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.marker_component.LobbyFlashMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.CombatMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.AreaMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase (Runtime class __bases__)
- cgf_components.marker_component.AreaMarker - **DECLARES_PROPERTY** -> cgf_components.marker_component.AreaMarker.disappearingRadius (Runtime property descriptor)
- cgf_components.marker_component.AreaMarker - **DECLARES_PROPERTY** -> cgf_components.marker_component.AreaMarker.areaRadius (Runtime property descriptor)
- cgf_components.marker_component.AreaMarker - **DECLARES_PROPERTY** -> cgf_components.marker_component.AreaMarker.reverseDisappearing (Runtime property descriptor)
- cgf_components.marker_component.AreaMarker - **DECLARES_METHOD** -> cgf_components.marker_component.AreaMarker.getDistanceToArea (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- cgf_components.marker_component.WindowImpl - **DECLARES_METHOD** -> cgf_components.marker_component.WindowImpl._onClosed (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl - **DECLARES_METHOD** -> cgf_components.marker_component.WindowImpl._onMinimize (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl - **DECLARES_METHOD** -> cgf_components.marker_component.WindowImpl.center (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl - **DECLARES_PROPERTY** -> cgf_components.marker_component.WindowImpl.area (Runtime property descriptor)
- cgf_components.marker_component.WindowImpl - **DECLARES_METHOD** -> cgf_components.marker_component.WindowImpl.move (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl - **DECLARES_METHOD** -> cgf_components.marker_component.WindowImpl.cascade (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl - **DECLARES_METHOD** -> cgf_components.marker_component.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- cgf_components.marker_component.WindowImpl - **DECLARES_PROPERTY** -> cgf_components.marker_component.WindowImpl.windowModel (Runtime property descriptor)
- cgf_components.marker_component.WindowImpl - **DECLARES_METHOD** -> cgf_components.marker_component.WindowImpl._onDecoratorReady (Runtime class dictionary)
- cgf_components.marker_component - **IMPORTS** -> EntitySync (Runtime module namespace reference)
- cgf_components.marker_component.LobbyFlashMarkerVisibility - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.IGuiLoader - **DECLARES_PROPERTY** -> cgf_components.marker_component.IGuiLoader.entitiesFactory (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader - **DECLARES_PROPERTY** -> cgf_components.marker_component.IGuiLoader.scale (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader - **DECLARES_PROPERTY** -> cgf_components.marker_component.IGuiLoader.resourceManager (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader - **DECLARES_PROPERTY** -> cgf_components.marker_component.IGuiLoader.uiLogger (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader - **DECLARES_PROPERTY** -> cgf_components.marker_component.IGuiLoader.formatters (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IGuiLoader.fini (Runtime class dictionary)
- cgf_components.marker_component.IGuiLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IGuiLoader.init (Runtime class dictionary)
- cgf_components.marker_component.IGuiLoader - **DECLARES_PROPERTY** -> cgf_components.marker_component.IGuiLoader.layoutManager (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader - **DECLARES_PROPERTY** -> cgf_components.marker_component.IGuiLoader.windowsManager (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader - **DECLARES_PROPERTY** -> cgf_components.marker_component.IGuiLoader.systemLocale (Runtime property descriptor)
- cgf_components.marker_component.IGuiLoader - **DECLARES_PROPERTY** -> cgf_components.marker_component.IGuiLoader.tutorial (Runtime property descriptor)
- cgf_components.marker_component.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- cgf_components.marker_component - **IMPORTS** -> Math (Runtime module namespace reference)
- cgf_components.marker_component - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.marker_component - **IMPORTS** -> importlib (Runtime module namespace reference)
- cgf_components.marker_component.ComponentBitMask - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- cgf_components.marker_component.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.marker_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.marker_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.marker_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.marker_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.marker_component.ComponentProperty - **DECLARES_METHOD** -> cgf_components.marker_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.marker_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.marker_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.marker_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.marker_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.marker_component - **IMPORTS** -> math_utils (Runtime module namespace reference)
- cgf_components.marker_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.marker_component.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.marker_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.marker_component.CombatMarkerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.marker_component.CombatMarkerSystem - **DECLARES_METHOD** -> cgf_components.marker_component.CombatMarkerSystem.update (Runtime class dictionary)
- cgf_components.marker_component.CombatMarkerSystem - **DECLARES_METHOD** -> cgf_components.marker_component.CombatMarkerSystem.onRemovedMarker (Runtime class dictionary)
- cgf_components.marker_component.CombatMarkerSystem - **DECLARES_METHOD** -> cgf_components.marker_component.CombatMarkerSystem.onAddedMarker (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersVisibilitySystem.handleVisibilityRemoved (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersVisibilitySystem.update (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromNonHeroTank (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersVisibilitySystem.handleVisibilityAdded (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__activateMarkerFromHeroTank (Runtime class dictionary)
- cgf_components.marker_component.LobbyMarkersVisibilitySystem - **DECLARES_METHOD** -> cgf_components.marker_component.LobbyMarkersVisibilitySystem._LobbyMarkersVisibilitySystem__onHeroTankAction (Runtime class dictionary)
- cgf_components.marker_component - **IMPORTS** -> Event (Runtime module namespace reference)
- cgf_components.marker_component - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_components.marker_component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.marker_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.marker_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.marker_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.start (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.exit (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.marker_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.stop (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.marker_component.IBattleSessionProvider.shared (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.marker_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- cgf_components.marker_component.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.marker_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.changeSpace (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.getWaitingWorker (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.createBattle (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.switchAccountEntity (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.attachCursor (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.getAppStateID (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.fini (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.createLobby (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.detachCursor (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.showLobby (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.getSpaceID (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.syncCursor (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.destroyLobby (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.getDefBattleApp (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.init (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.getApp (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.handleKey (Runtime class dictionary)
- cgf_components.marker_component.IAppLoader - **DECLARES_METHOD** -> cgf_components.marker_component.IAppLoader.destroyBattle (Runtime class dictionary)
- cgf_components.marker_component.GamefaceMarkerComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.marker_component.GamefaceMarkerComponent - **DECLARES_PROPERTY** -> cgf_components.marker_component.GamefaceMarkerComponent.windowID (Runtime property descriptor)
- cgf_components.marker_component.GamefaceMarkerComponent - **DECLARES_PROPERTY** -> cgf_components.marker_component.GamefaceMarkerComponent.viewName (Runtime property descriptor)
- cgf_components.marker_component.GamefaceMarkerComponent - **DECLARES_PROPERTY** -> cgf_components.marker_component.GamefaceMarkerComponent.viewPath (Runtime property descriptor)
- cgf_components.marker_component.GamefaceMarkerComponent - **DECLARES_PROPERTY** -> cgf_components.marker_component.GamefaceMarkerComponent.visibleDistance (Runtime property descriptor)
- cgf_components.marker_component.GamefaceMarkerComponent - **DECLARES_PROPERTY** -> cgf_components.marker_component.GamefaceMarkerComponent.viewKey (Runtime property descriptor)
- cgf_components.marker_component.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)