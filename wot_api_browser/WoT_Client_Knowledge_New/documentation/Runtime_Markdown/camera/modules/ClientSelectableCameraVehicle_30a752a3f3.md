# ClientSelectableCameraVehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/ClientSelectableCameraVehicle
- **Objects:** 148
- **Updated:** 2026-12-02 10:56:46

## Objects

### ClientSelectableCameraVehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ClientSelectableCameraVehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ClientSelectableCameraObject", 
    "ClientSelectableCameraVehicle", 
    "EdgeHighlightComponent", 
    "HangarVehicleAppearance", 
    "Math", 
    "ModelStates", 
    "TankPartIndexes", 
    "_VehicleTransformParams", 
    "absolute_import", 
    "hangarCFG", 
    "namedtuple", 
    "stripOptionalDeviceFromVehicleCompactDescr"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_ClientSelectableCameraVehicle__createFakeShadow", 
    "_ClientSelectableCameraVehicle__descriptorRequiresRecreate", 
    "_ClientSelectableCameraVehicle__isHighlightable", 
    "_ClientSelectableCameraVehicle__restoreTransform", 
    "_ClientSelectableCameraVehicle__setFakeShadowModelTransform", 
    "_ClientSelectableCameraVehicle__setVehicleModelTransformImpl", 
    "_ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance", 
    "_addEdgeDetect", 
    "_createAppearance", 
    "_delEdgeDetect", 
    "_getModelHeight", 
    "_onVehicleLoaded", 
    "_onVehicleRefreshed", 
    "_resetVehicleModelTransform", 
    "_setVehicleModelTransform", 
    "appearance", 
    "isVehicleLoaded", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites", 
    "recreateVehicle", 
    "removeVehicle", 
    "setSelectable", 
    "updateVehicleCustomization", 
    "updateVehicleDescriptor"
  ], 
  "bases": [
    "ClientSelectableCameraObject.ClientSelectableCameraObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, desc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPos, rotateYPR, shadowModelYOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._addEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._delEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._getModelHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleRefreshed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._resetVehicleModelTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._setVehicleModelTransform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.appearance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.isVehicleLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.setSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

**Additional Topics:** Vehicles, Client-Server Communication, Equipment and Consumables, Python API and Object Model

### ClientSelectableCameraVehicle.EdgeHighlightComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "colorIndex", 
    "drawMode", 
    "isFilled", 
    "playersTank"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### ClientSelectableCameraVehicle.EdgeHighlightComponent.colorIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### ClientSelectableCameraVehicle.EdgeHighlightComponent.drawMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### ClientSelectableCameraVehicle.EdgeHighlightComponent.isFilled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### ClientSelectableCameraVehicle.EdgeHighlightComponent.playersTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

**Additional Topics:** Vehicles, Client-Server Communication, Entities and Components, Equipment and Consumables

### ClientSelectableCameraVehicle.HangarVehicleAppearance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 101, 
  "attribute_names": [
    "_HangarVehicleAppearance__ROOT_NODE_NAME", 
    "_HangarVehicleAppearance__applyAttachmentsVisibility", 
    "_HangarVehicleAppearance__applyCustomization", 
    "_HangarVehicleAppearance__applyToAnchorLocation", 
    "_HangarVehicleAppearance__assembleModel", 
    "_HangarVehicleAppearance__clearCustomLogicComponents", 
    "_HangarVehicleAppearance__correctTurretYaw", 
    "_HangarVehicleAppearance__doFinalSetup", 
    "_HangarVehicleAppearance__fireResourcesLoadedEvent", 
    "_HangarVehicleAppearance__getAnchorHelper", 
    "_HangarVehicleAppearance__getAnchorHelperById", 
    "_HangarVehicleAppearance__getAttachedPartIdx", 
    "_HangarVehicleAppearance__getDecalCorners", 
    "_HangarVehicleAppearance__getEmblemAnchorHelper", 
    "_HangarVehicleAppearance__getGunNode", 
    "_HangarVehicleAppearance__getHullCentralPoint", 
    "_HangarVehicleAppearance__getStyleProgressionOutfitData", 
    "_HangarVehicleAppearance__getTurretYawForAnchor", 
    "_HangarVehicleAppearance__handleAttachmentsUpdated", 
    "_HangarVehicleAppearance__handleEntityUpdated", 
    "_HangarVehicleAppearance__initAnchorsHelpers", 
    "_HangarVehicleAppearance__initAnchorsParams", 
    "_HangarVehicleAppearance__onAnimatorsLoaded", 
    "_HangarVehicleAppearance__onAttachmentLoaded", 
    "_HangarVehicleAppearance__onClanDBIDRetrieved", 
    "_HangarVehicleAppearance__onItemsCacheSyncCompleted", 
    "_HangarVehicleAppearance__onResourcesLoaded", 
    "_HangarVehicleAppearance__onSettingsChanged", 
    "_HangarVehicleAppearance__onVehicleChanged", 
    "_HangarVehicleAppearance__reload", 
    "_HangarVehicleAppearance__reloadShadowManagerTarget", 
    "_HangarVehicleAppearance__setGunMatrix", 
    "_HangarVehicleAppearance__setupModel", 
    "_HangarVehicleAppearance__startBuild", 
    "_HangarVehicleAppearance__updateAnchorHelperWithId", 
    "_HangarVehicleAppearance__updateAnchorsParams", 
    "_HangarVehicleAppearance__updateCamouflage", 
    "_HangarVehicleAppearance__updateCustomLogicComponents", 
    "_HangarVehicleAppearance__updateDecals", 
    "_HangarVehicleAppearance__updatePaint", 
    "_HangarVehicleAppearance__updateProjectionDecals", 
    "_HangarVehicleAppearance__updateStyleProgression", 
    "_cameraPartsIdx", 
    "_connectCollider", 
    "_getActiveOutfit", 
    "_getColliderType", 
    "_getGunPitch", 
    "_getThisVehicleDossierInsigniaRank", 
    "_getTurretYaw", 
    "_initDirtComponent", 
    "_recreateLinks", 
    "_reloadColliderType", 
    "_requestClanDBIDForStickers", 
    "_reset", 
    "attachments", 
    "collisions", 
    "compoundModel", 
    "computeFullVehicleLength", 
    "computeVehicleHeight", 
    "computeVehicleLength", 
    "customizationService", 
    "destroy", 
    "fakeShadowDefinedInHullTexture", 
    "fashion", 
    "fashions", 
    "filter", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getGunPitch", 
    "getVehicleCentralPoint", 
    "id", 
    "isCompositionReady", 
    "isDestroyed", 
    "isLoaded", 
    "isReady", 
    "itemsCache", 
    "itemsFactory", 
    "loadState", 
    "modelsSetParams", 
    "onActivate", 
    "outfit", 
    "recreate", 
    "recreateRequired", 
    "refresh", 
    "remove", 
    "rotateGunForAngle", 
    "rotateGunToDefault", 
    "rotateTurretForAnchor", 
    "setCompositionReady", 
    "settingsCore", 
    "slotPrefabs", 
    "turretAndGunAngles", 
    "typeDescriptor", 
    "updateAnchorsParams", 
    "updateAttachments", 
    "updateCustomization", 
    "vehicleState", 
    "vehicleStickers"
  ], 
  "bases": [
    "cgf_client_common.prefab_loader.PrefabLoader"
  ]
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Vehicles

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorLocation, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Battle Modes and Scenarios, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorHelper, defaultYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Resources and Configuration, Vehicles, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, normal, tankPartIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction, up, slotDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId, defaultYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, BigWorld Engine, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildInd, outfit, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Animation, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attachment, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, clanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Clans and Team Play, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateReason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Client-Server Communication, Hangar and Garage, Vehicles, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildInd, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Resources and Configuration, Vehicles, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc, vState, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildIdx, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Battle Modes and Scenarios, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__startBuild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc, vState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId, newAnchorHelper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankPartsToUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Vehicles, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance._cameraPartsIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._connectCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getActiveOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getColliderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._initDirtComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dirtComponent, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._recreateLinks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._reloadColliderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance._requestClanDBIDForStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Client-Server Communication, Hangar and Garage, Vehicles, Clans and Team Play

### ClientSelectableCameraVehicle.HangarVehicleAppearance._reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.compoundModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Battle Modes and Scenarios, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance.computeFullVehicleLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.fakeShadowDefinedInHullTexture

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.fashion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.fashions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getVehicleCentralPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isCompositionReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.loadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.modelsSetParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Battle Modes and Scenarios, Client-Server Communication

### ClientSelectableCameraVehicle.HangarVehicleAppearance.onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.outfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.recreate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.recreateRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newOutfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.refresh

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunForAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunPitchAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunToDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateTurretForAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.setCompositionReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ready)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.slotPrefabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.typeDescriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAttachments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevAttachments)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.updateCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Vehicles

### ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleStickers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraVehicle.ModelStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DESTROYED", 
    "EXPLODED", 
    "UNDAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.TankPartIndexes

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

**Additional Topics:** Vehicles, Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraVehicle.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle.TankPartIndexes"
}

**Additional Topics:** Vehicles, Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraVehicle._VehicleTransformParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_VehicleTransformParams(targetPos, rotateYPR, shadowModelYOffset)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "rotateYPR", 
    "shadowModelYOffset", 
    "targetPos"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle._VehicleTransformParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle._VehicleTransformParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _VehicleTransformParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle._VehicleTransformParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _VehicleTransformParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle._VehicleTransformParams.rotateYPR

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle._VehicleTransformParams.shadowModelYOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle._VehicleTransformParams.targetPos

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.hangarCFG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableCameraVehicle.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### ClientSelectableCameraVehicle.stripOptionalDeviceFromVehicleCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- ClientSelectableCameraVehicle.EdgeHighlightComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- ClientSelectableCameraVehicle.EdgeHighlightComponent - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.EdgeHighlightComponent.colorIndex (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.EdgeHighlightComponent.isFilled (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.EdgeHighlightComponent.drawMode (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.EdgeHighlightComponent.playersTank (Runtime property descriptor)
- ClientSelectableCameraVehicle._VehicleTransformParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- ClientSelectableCameraVehicle._VehicleTransformParams - **DECLARES_METHOD** -> ClientSelectableCameraVehicle._VehicleTransformParams._make (Runtime class dictionary)
- ClientSelectableCameraVehicle._VehicleTransformParams - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle._VehicleTransformParams.rotateYPR (Runtime property descriptor)
- ClientSelectableCameraVehicle._VehicleTransformParams - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle._VehicleTransformParams.shadowModelYOffset (Runtime property descriptor)
- ClientSelectableCameraVehicle._VehicleTransformParams - **DECLARES_METHOD** -> ClientSelectableCameraVehicle._VehicleTransformParams._replace (Runtime class dictionary)
- ClientSelectableCameraVehicle._VehicleTransformParams - **DECLARES_METHOD** -> ClientSelectableCameraVehicle._VehicleTransformParams._asdict (Runtime class dictionary)
- ClientSelectableCameraVehicle._VehicleTransformParams - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle._VehicleTransformParams.targetPos (Runtime property descriptor)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.ClientSelectableCameraObject.state (Runtime property descriptor)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraObject.setState (Runtime class dictionary)
- ClientSelectableCameraVehicle.ModelStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **INHERITS** -> ClientSelectableCameraObject.ClientSelectableCameraObject (Runtime class __bases__)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.recreateVehicle (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._delEdgeDetect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._setVehicleModelTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleCustomization (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.removeVehicle (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._addEdgeDetect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleDescriptor (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.prerequisites (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onEnterWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._resetVehicleModelTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onLeaveWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.appearance (Runtime property descriptor)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.isVehicleLoaded (Runtime property descriptor)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._createAppearance (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._getModelHeight (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.setSelectable (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleRefreshed (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **INHERITS** -> cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.isReady (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.onActivate (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.recreate (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.loadState (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.isLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.setCompositionReady (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateTurretForAnchor (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._getColliderType (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._reloadColliderType (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.recreateRequired (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._getActiveOutfit (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._reset (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._getTurretYaw (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.isDestroyed (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleHeight (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.compoundModel (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._cameraPartsIdx (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._recreateLinks (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setupModel (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAttachments (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._connectCollider (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.getAnchorParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.getVehicleCentralPoint (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleLength (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.remove (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.isCompositionReady (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunToDefault (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._initDirtComponent (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.fashion (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.attachments (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.getCentralPointForArea (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleState (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.refresh (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.typeDescriptor (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleStickers (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.fakeShadowDefinedInHullTexture (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.id (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.collisions (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.slotPrefabs (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.destroy (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.computeFullVehicleLength (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.updateCustomization (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunForAngle (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.getGunPitch (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.outfit (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__startBuild (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reload (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._getGunPitch (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.modelsSetParams (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.filter (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_PROPERTY** -> ClientSelectableCameraVehicle.HangarVehicleAppearance.fashions (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor (Runtime class dictionary)
- ClientSelectableCameraVehicle - **IMPORTS** -> CGF (Runtime module namespace reference)
- ClientSelectableCameraVehicle - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- ClientSelectableCameraVehicle.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraVehicle.TankPartIndexes - **DECLARES_METHOD** -> ClientSelectableCameraVehicle.TankPartIndexes.getName (Runtime class dictionary)
- ClientSelectableCameraVehicle - **IMPORTS** -> Math (Runtime module namespace reference)