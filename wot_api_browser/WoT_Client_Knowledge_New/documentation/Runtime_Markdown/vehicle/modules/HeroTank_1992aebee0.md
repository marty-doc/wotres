# HeroTank

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicles
- **Identifier:** REPL://module/HeroTank
- **Objects:** 256
- **Updated:** 2026-12-02 10:56:54

## Objects

### HeroTank

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/HeroTank.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ClientSelectableCameraVehicle", 
    "EVENT_BUS_SCOPE", 
    "GUI_ITEM_TYPE", 
    "HangarVehicleAppearance", 
    "HeroTank", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IHeroTankController", 
    "ILimitedUIController", 
    "IS_DEVELOPMENT", 
    "LUI_RULES", 
    "ModelStates", 
    "SeasonType", 
    "TYPE_CHECKING", 
    "_HeroTankAppearance", 
    "absolute_import", 
    "debugReloadHero", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "math", 
    "random", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle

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

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, desc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Python API and Object Model

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Store and Purchases

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPos, rotateYPR, shadowModelYOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._addEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Detection and Visibility, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._delEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Detection and Visibility, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._getModelHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._onVehicleRefreshed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._resetVehicleModelTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle._setVehicleModelTransform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle.appearance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle.isVehicleLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle.setSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle.updateVehicleCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### HeroTank.ClientSelectableCameraVehicle.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ClientSelectableCameraVehicle"
}

### HeroTank.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### HeroTank.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### HeroTank.HangarVehicleAppearance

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

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorLocation, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorHelper, defaultYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Resources and Configuration

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, normal, tankPartIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction, up, slotDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId, defaultYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildInd, outfit, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attachment, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, clanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateReason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildInd, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Resources and Configuration

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc, vState, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__setupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildIdx, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__startBuild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc, vState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId, newAnchorHelper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankPartsToUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### HeroTank.HangarVehicleAppearance._cameraPartsIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._connectCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._getActiveOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._getColliderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._initDirtComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dirtComponent, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._recreateLinks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._reloadColliderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._requestClanDBIDForStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance._reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.compoundModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.computeFullVehicleLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.computeVehicleHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.computeVehicleLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.fakeShadowDefinedInHullTexture

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.fashion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.fashions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.getVehicleCentralPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.isCompositionReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.isDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.loadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.modelsSetParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.outfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.recreate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.recreateRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newOutfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.refresh

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.rotateGunForAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunPitchAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.rotateGunToDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.rotateTurretForAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.setCompositionReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ready)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.slotPrefabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.typeDescriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.updateAttachments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevAttachments)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.updateCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization

### HeroTank.HangarVehicleAppearance.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HangarVehicleAppearance.vehicleStickers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### HeroTank.HeroTank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HeroTank__c11nService", 
    "_HeroTank__getVehicleDescriptorByIntCD", 
    "_HeroTank__isInPreview", 
    "_HeroTank__limitedUIController", 
    "_HeroTank__updateHeroTankVisibility", 
    "_createAppearance", 
    "_hangarSpace", 
    "_heroTankCtrl", 
    "_onVehicleDestroy", 
    "_onVehicleLoaded", 
    "_updateHeroTank", 
    "_updateInteractive", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "recreateVehicle", 
    "removeModelFromScene"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

**Additional Topics:** Equipment and Consumables

### HeroTank.HeroTank._HeroTank__getVehicleDescriptorByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

### HeroTank.HeroTank._HeroTank__isInPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Equipment and Consumables, User Interface

### HeroTank.HeroTank._HeroTank__updateHeroTankVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### HeroTank.HeroTank._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### HeroTank.HeroTank._onVehicleDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### HeroTank.HeroTank._onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Equipment and Consumables

### HeroTank.HeroTank._updateHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Equipment and Consumables

### HeroTank.HeroTank._updateInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Equipment and Consumables

### HeroTank.HeroTank.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Equipment and Consumables

### HeroTank.HeroTank.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Equipment and Consumables

### HeroTank.HeroTank.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### HeroTank.HeroTank.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Equipment and Consumables

### HeroTank.HeroTank.removeModelFromScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.HeroTank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### HeroTank.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### HeroTank.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### HeroTank.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### HeroTank.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### HeroTank.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives, Progression and Economy

### HeroTank.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### HeroTank.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives, Progression and Economy

### HeroTank.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### HeroTank.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### HeroTank.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### HeroTank.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### HeroTank.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### HeroTank.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### HeroTank.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage

### HeroTank.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### HeroTank.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

### HeroTank.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### HeroTank.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### HeroTank.IHeroTankController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "isEnabled", 
    "onInteractive", 
    "onUpdated", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.IHeroTankController.getCurrentFromBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.IHeroTankController.getCurrentRelatedURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.IHeroTankController.getCurrentShopUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### HeroTank.IHeroTankController.getCurrentTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.IHeroTankController.getCurrentTankCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### HeroTank.IHeroTankController.getCurrentTankStyleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables

### HeroTank.IHeroTankController.getCurrentVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.IHeroTankController.getRandomTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.IHeroTankController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.IHeroTankController.setDebugTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debugTankCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### HeroTank.IHeroTankController.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.IHeroTankController.setInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.IHeroTankController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### HeroTank.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### HeroTank.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeroTank.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### HeroTank.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### HeroTank.ModelStates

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### HeroTank.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### HeroTank.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank.SeasonType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### HeroTank.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### HeroTank._HeroTankAppearance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_c11nService", 
    "_getActiveOutfit", 
    "_getGunPitch", 
    "_getTurretYaw", 
    "_heroTankCtrl"
  ], 
  "bases": [
    "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### HeroTank._HeroTankAppearance._getActiveOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank._HeroTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### HeroTank._HeroTankAppearance._getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank._HeroTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### HeroTank._HeroTankAppearance._getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeroTank._HeroTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Turrets and Guns

### HeroTank.debugReloadHero

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### HeroTank.g_currentPreviewVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- HeroTank.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.buyItems (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.setDOFenabled (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.fini (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.createCtx (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.destroyCtx (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getCamouflages (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.resetHighlighting (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.closeCustomization (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getStyles (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.init (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.showCustomization (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getPaints (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.selectRegions (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getItems (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.stopHighlighter (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_PROPERTY** -> HeroTank.ICustomizationService.isOver3dScene (Runtime property descriptor)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getHightlighter (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getAnchorParams (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.startHighlighter (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getSelectionMode (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.setDOFparams (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_PROPERTY** -> HeroTank.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getItemByID (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.isRegionSelected (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getCtx (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.highlightRegions (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.getItemByCD (Runtime class dictionary)
- HeroTank.ICustomizationService - **DECLARES_METHOD** -> HeroTank.ICustomizationService.sellItem (Runtime class dictionary)
- HeroTank._HeroTankAppearance - **INHERITS** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance (Runtime class __bases__)
- HeroTank._HeroTankAppearance - **DECLARES_METHOD** -> HeroTank._HeroTankAppearance._getActiveOutfit (Runtime class dictionary)
- HeroTank._HeroTankAppearance - **DECLARES_METHOD** -> HeroTank._HeroTankAppearance._getGunPitch (Runtime class dictionary)
- HeroTank._HeroTankAppearance - **DECLARES_METHOD** -> HeroTank._HeroTankAppearance._getTurretYaw (Runtime class dictionary)
- HeroTank - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- HeroTank - **IMPORTS** -> random (Runtime module namespace reference)
- HeroTank.IHeroTankController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.isEnabled (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.setEnabled (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.setInteractive (Runtime class dictionary)
- HeroTank.IHeroTankController - **DECLARES_METHOD** -> HeroTank.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- HeroTank.ModelStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HeroTank - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- HeroTank.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HeroTank.SeasonType - **DECLARES_METHOD** -> HeroTank.SeasonType.fromArenaKind (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **INHERITS** -> ClientSelectableCameraObject.ClientSelectableCameraObject (Runtime class __bases__)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle.recreateVehicle (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._delEdgeDetect (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._setVehicleModelTransform (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle.updateVehicleCustomization (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle.removeVehicle (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._addEdgeDetect (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle.updateVehicleDescriptor (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle.prerequisites (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle.onEnterWorld (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._resetVehicleModelTransform (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle.onLeaveWorld (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_PROPERTY** -> HeroTank.ClientSelectableCameraVehicle.appearance (Runtime property descriptor)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._onVehicleLoaded (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_PROPERTY** -> HeroTank.ClientSelectableCameraVehicle.isVehicleLoaded (Runtime property descriptor)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._createAppearance (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._getModelHeight (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle.setSelectable (Runtime class dictionary)
- HeroTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> HeroTank.ClientSelectableCameraVehicle._onVehicleRefreshed (Runtime class dictionary)
- HeroTank.HeroTank - **INHERITS** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank.onMouseClick (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank.recreateVehicle (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank._onVehicleDestroy (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank.removeModelFromScene (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank._HeroTank__isInPreview (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank._updateInteractive (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank.onEnterWorld (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank._updateHeroTank (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank.onLeaveWorld (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank._HeroTank__updateHeroTankVisibility (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank._onVehicleLoaded (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank._createAppearance (Runtime class dictionary)
- HeroTank.HeroTank - **DECLARES_METHOD** -> HeroTank.HeroTank._HeroTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- HeroTank.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- HeroTank - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- HeroTank.HangarVehicleAppearance - **INHERITS** -> cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.isReady (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.onActivate (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.updateAnchorsParams (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.recreate (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.loadState (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.isLoaded (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.setCompositionReady (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.rotateTurretForAnchor (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._getColliderType (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._reloadColliderType (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.recreateRequired (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._getActiveOutfit (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._reset (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._getTurretYaw (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.isDestroyed (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.computeVehicleHeight (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.compoundModel (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance._cameraPartsIdx (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._recreateLinks (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__setupModel (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.updateAttachments (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._connectCollider (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.getAnchorParams (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.getVehicleCentralPoint (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.computeVehicleLength (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.remove (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.isCompositionReady (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.rotateGunToDefault (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._initDirtComponent (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.fashion (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.attachments (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.getCentralPointForArea (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.vehicleState (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.refresh (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.typeDescriptor (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.vehicleStickers (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.fakeShadowDefinedInHullTexture (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.id (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.collisions (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.slotPrefabs (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.destroy (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.computeFullVehicleLength (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.updateCustomization (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.rotateGunForAngle (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance.getGunPitch (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.outfit (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__startBuild (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__reload (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._getGunPitch (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.modelsSetParams (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.filter (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization (Runtime class dictionary)
- HeroTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> HeroTank.HangarVehicleAppearance.fashions (Runtime property descriptor)
- HeroTank.HangarVehicleAppearance - **DECLARES_METHOD** -> HeroTank.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor (Runtime class dictionary)
- HeroTank - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- HeroTank - **IMPORTS** -> math (Runtime module namespace reference)
- HeroTank.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.getAnchorParams (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.isModelLoaded (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.removeVehicle (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.visibilityMask (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.space (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.init (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.refreshSpace (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.destroy (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.isPremium (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.spaceInited (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.spaceID (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.spacePath (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.spaceLoading (Runtime class dictionary)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.inited (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_PROPERTY** -> HeroTank.IHangarSpace.videoCameraController (Runtime property descriptor)
- HeroTank.IHangarSpace - **DECLARES_METHOD** -> HeroTank.IHangarSpace.updateVehicle (Runtime class dictionary)
- HeroTank.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- HeroTank.ILimitedUIController - **DECLARES_PROPERTY** -> HeroTank.ILimitedUIController.isInited (Runtime property descriptor)
- HeroTank.ILimitedUIController - **DECLARES_METHOD** -> HeroTank.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- HeroTank.ILimitedUIController - **DECLARES_METHOD** -> HeroTank.ILimitedUIController.stopObserves (Runtime class dictionary)
- HeroTank.ILimitedUIController - **DECLARES_METHOD** -> HeroTank.ILimitedUIController.completeRule (Runtime class dictionary)
- HeroTank.ILimitedUIController - **DECLARES_METHOD** -> HeroTank.ILimitedUIController.completeAllRules (Runtime class dictionary)
- HeroTank.ILimitedUIController - **DECLARES_METHOD** -> HeroTank.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- HeroTank.ILimitedUIController - **DECLARES_PROPERTY** -> HeroTank.ILimitedUIController.isEnabled (Runtime property descriptor)
- HeroTank.ILimitedUIController - **DECLARES_METHOD** -> HeroTank.ILimitedUIController.startObserves (Runtime class dictionary)
- HeroTank.ILimitedUIController - **DECLARES_PROPERTY** -> HeroTank.ILimitedUIController.version (Runtime property descriptor)
- HeroTank.ILimitedUIController - **DECLARES_METHOD** -> HeroTank.ILimitedUIController.stopObserve (Runtime class dictionary)
- HeroTank.ILimitedUIController - **DECLARES_PROPERTY** -> HeroTank.ILimitedUIController.configVersion (Runtime property descriptor)
- HeroTank.ILimitedUIController - **DECLARES_METHOD** -> HeroTank.ILimitedUIController.startObserve (Runtime class dictionary)
- HeroTank.ILimitedUIController - **DECLARES_PROPERTY** -> HeroTank.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- HeroTank.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)