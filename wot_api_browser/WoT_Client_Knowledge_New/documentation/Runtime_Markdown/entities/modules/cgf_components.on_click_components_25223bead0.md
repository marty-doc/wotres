# cgf_components.on_click_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.on_click_components
- **Objects:** 113
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.on_click_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/on_click_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CGF", 
    "ClickSystem", 
    "ClickVSEComponentsSystem", 
    "ClientSelectableComponentsSystem", 
    "ComponentProperty", 
    "IHangarSpace", 
    "ILobbyContext", 
    "IS_CLIENT", 
    "IsHoveredComponent", 
    "MarathonConfig", 
    "OpenBrowserOnClickComponent", 
    "SelectionComponent", 
    "URLMacros", 
    "URL_PROVIDERS", 
    "VIEW_ALIAS", 
    "VSEComponent", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "getMarathonVideoUrl", 
    "logging", 
    "registerComponent", 
    "showBrowserOverlayView"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.ClickSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ClickIterate", 
    "Reactions", 
    "_hangarSpace", 
    "_onMouseDown", 
    "_onMouseUp", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ClickSystem._onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ClickSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Platform and System Integration

### cgf_components.on_click_components.ClickSystem._onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ClickSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Platform and System Integration

### cgf_components.on_click_components.ClickSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ClickSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ClickSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ClickSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ClickVSEComponentsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ComponentActivated", 
    "ComponentDeactivated", 
    "Reactions", 
    "handleComponentAdded", 
    "handleComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ClickVSEComponentsSystem.handleComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectionComponent, vseComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ClickVSEComponentsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ClickVSEComponentsSystem.handleComponentRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectionComponent, vseComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ClickVSEComponentsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ClickVSEComponentsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ClickVSEComponentsSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ClientSelectableComponentsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BrowserActivated", 
    "BrowserDeactivated", 
    "Reactions", 
    "handleOpenBrowserOnClickAdded", 
    "handleOpenBrowserOnClickRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ClientSelectableComponentsSystem.handleOpenBrowserOnClickAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, openBrowserOnClickComponent, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ClientSelectableComponentsSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ClientSelectableComponentsSystem.handleOpenBrowserOnClickRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, openBrowserOnClickComponent, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ClientSelectableComponentsSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ClientSelectableComponentsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ClientSelectableComponentsSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.ComponentProperty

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

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_click_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_click_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

### cgf_components.on_click_components.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

### cgf_components.on_click_components.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### cgf_components.on_click_components.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.on_click_components.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### cgf_components.on_click_components.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.on_click_components.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.on_click_components.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.on_click_components.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.on_click_components.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### cgf_components.on_click_components.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.on_click_components.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.on_click_components.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.on_click_components.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.on_click_components.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.on_click_components.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.on_click_components.IsHoveredComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.MarathonConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EMPTY_PATH", 
    "FINISH_SALE_TIME", 
    "REWARD_STYLE_URL_IGB", 
    "REWARD_VEHICLE_URL", 
    "REWARD_VEHICLE_URL_IGB", 
    "URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### cgf_components.on_click_components.OpenBrowserOnClickComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_OpenBrowserOnClickComponent__openBrowser", 
    "doAction", 
    "domain", 
    "editorTitle", 
    "urlProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.OpenBrowserOnClickComponent._OpenBrowserOnClickComponent__openBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.OpenBrowserOnClickComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.OpenBrowserOnClickComponent.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.OpenBrowserOnClickComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.SelectionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "highlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.VIEW_ALIAS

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

**Additional Topics:** User Interface, Equipment and Consumables

### cgf_components.on_click_components.VSEComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "context", 
    "setInputParameter", 
    "setOptionalInputParam", 
    "setVariables", 
    "start", 
    "stop", 
    "triggerEvent"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.VSEComponent.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_click_components.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.on_click_components.VSEComponent.setInputParameter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Localization and Text

### cgf_components.on_click_components.VSEComponent.setOptionalInputParam

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Localization and Text

### cgf_components.on_click_components.VSEComponent.setVariables

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.VSEComponent.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.VSEComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.VSEComponent.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.VSEComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.VSEComponent.triggerEvent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_click_components.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### cgf_components.on_click_components._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### cgf_components.on_click_components.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.on_click_components.getMarathonVideoUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_click_components.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- cgf_components.on_click_components.IsHoveredComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_click_components.OpenBrowserOnClickComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_click_components.OpenBrowserOnClickComponent - **DECLARES_METHOD** -> cgf_components.on_click_components.OpenBrowserOnClickComponent.doAction (Runtime class dictionary)
- cgf_components.on_click_components.OpenBrowserOnClickComponent - **DECLARES_METHOD** -> cgf_components.on_click_components.OpenBrowserOnClickComponent._OpenBrowserOnClickComponent__openBrowser (Runtime class dictionary)
- cgf_components.on_click_components.ClickSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.on_click_components.ClickSystem - **DECLARES_METHOD** -> cgf_components.on_click_components.ClickSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.on_click_components.ClickSystem - **DECLARES_METHOD** -> cgf_components.on_click_components.ClickSystem._onMouseDown (Runtime class dictionary)
- cgf_components.on_click_components.ClickSystem - **DECLARES_METHOD** -> cgf_components.on_click_components.ClickSystem._onMouseUp (Runtime class dictionary)
- cgf_components.on_click_components.ClickSystem - **DECLARES_METHOD** -> cgf_components.on_click_components.ClickSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.on_click_components.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- cgf_components.on_click_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.on_click_components - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.on_click_components.VSEComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.on_click_components.VSEComponent - **DECLARES_METHOD** -> cgf_components.on_click_components.VSEComponent.start (Runtime class dictionary)
- cgf_components.on_click_components.VSEComponent - **DECLARES_METHOD** -> cgf_components.on_click_components.VSEComponent.triggerEvent (Runtime class dictionary)
- cgf_components.on_click_components.VSEComponent - **DECLARES_PROPERTY** -> cgf_components.on_click_components.VSEComponent.context (Runtime property descriptor)
- cgf_components.on_click_components.VSEComponent - **DECLARES_METHOD** -> cgf_components.on_click_components.VSEComponent.setInputParameter (Runtime class dictionary)
- cgf_components.on_click_components.VSEComponent - **DECLARES_METHOD** -> cgf_components.on_click_components.VSEComponent.setOptionalInputParam (Runtime class dictionary)
- cgf_components.on_click_components.VSEComponent - **DECLARES_METHOD** -> cgf_components.on_click_components.VSEComponent.stop (Runtime class dictionary)
- cgf_components.on_click_components.VSEComponent - **DECLARES_METHOD** -> cgf_components.on_click_components.VSEComponent.setVariables (Runtime class dictionary)
- cgf_components.on_click_components.MarathonConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_click_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_click_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_click_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.on_click_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_click_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.on_click_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components.on_click_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.on_click_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_click_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.on_click_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_click_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.on_click_components.ClickVSEComponentsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.on_click_components.ClickVSEComponentsSystem - **DECLARES_METHOD** -> cgf_components.on_click_components.ClickVSEComponentsSystem.handleComponentAdded (Runtime class dictionary)
- cgf_components.on_click_components.ClickVSEComponentsSystem - **DECLARES_METHOD** -> cgf_components.on_click_components.ClickVSEComponentsSystem.handleComponentRemoved (Runtime class dictionary)
- cgf_components.on_click_components.ClickVSEComponentsSystem - **DECLARES_METHOD** -> cgf_components.on_click_components.ClickVSEComponentsSystem.update (Runtime class dictionary)
- cgf_components.on_click_components.SelectionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_click_components - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.on_click_components.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.getAnchorParams (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.isModelLoaded (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.removeVehicle (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.visibilityMask (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.space (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.init (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.refreshSpace (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.destroy (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.isPremium (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.spaceInited (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.spaceID (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.spacePath (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.spaceLoading (Runtime class dictionary)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.inited (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.on_click_components.IHangarSpace.videoCameraController (Runtime property descriptor)
- cgf_components.on_click_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.on_click_components.IHangarSpace.updateVehicle (Runtime class dictionary)
- cgf_components.on_click_components.ClientSelectableComponentsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.on_click_components.ClientSelectableComponentsSystem - **DECLARES_METHOD** -> cgf_components.on_click_components.ClientSelectableComponentsSystem.handleOpenBrowserOnClickRemoved (Runtime class dictionary)
- cgf_components.on_click_components.ClientSelectableComponentsSystem - **DECLARES_METHOD** -> cgf_components.on_click_components.ClientSelectableComponentsSystem.handleOpenBrowserOnClickAdded (Runtime class dictionary)
- cgf_components.on_click_components.ClientSelectableComponentsSystem - **DECLARES_METHOD** -> cgf_components.on_click_components.ClientSelectableComponentsSystem.update (Runtime class dictionary)
- cgf_components.on_click_components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.on_click_components.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_click_components.URLMacros - **DECLARES_METHOD** -> cgf_components.on_click_components.URLMacros.parse (Runtime class dictionary)
- cgf_components.on_click_components.URLMacros - **DECLARES_METHOD** -> cgf_components.on_click_components.URLMacros.clear (Runtime class dictionary)
- cgf_components.on_click_components.URLMacros - **DECLARES_METHOD** -> cgf_components.on_click_components.URLMacros._getUserMacrosName (Runtime class dictionary)
- cgf_components.on_click_components.URLMacros - **DECLARES_METHOD** -> cgf_components.on_click_components.URLMacros.hasMarcos (Runtime class dictionary)
- cgf_components.on_click_components.URLMacros - **DECLARES_METHOD** -> cgf_components.on_click_components.URLMacros._replace (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.getCredentials (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.getRegionCode (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.getServerSettings (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_PROPERTY** -> cgf_components.on_click_components.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.isAccountComplete (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.getPeripheryName (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.setCredentials (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.update (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.setServerSettings (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.setAccountComplete (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.getBattlesCount (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.clear (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.getGuiCtx (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_PROPERTY** -> cgf_components.on_click_components.ILobbyContext.collectUiStats (Runtime property descriptor)
- cgf_components.on_click_components.ILobbyContext - **DECLARES_METHOD** -> cgf_components.on_click_components.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)