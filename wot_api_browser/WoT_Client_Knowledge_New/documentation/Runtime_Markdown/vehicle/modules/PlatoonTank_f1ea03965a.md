# PlatoonTank

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicles
- **Identifier:** REPL://module/PlatoonTank
- **Objects:** 318
- **Updated:** 2026-12-02 10:57:01

## Objects

### PlatoonTank

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/PlatoonTank.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountCommands", 
    "ClientSelectableCameraVehicle", 
    "ColliderTypes", 
    "EVENT_BUS_SCOPE", 
    "GAME", 
    "HangarVehicleAppearance", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IPlatoonController", 
    "IS_DEVELOPMENT", 
    "ISettingsCore", 
    "ModelStates", 
    "PlatoonTank", 
    "PlatoonTankInfo", 
    "SeasonType", 
    "TYPE_CHECKING", 
    "_PlatoonTankAppearance", 
    "_logger", 
    "absolute_import", 
    "camouflages", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "math", 
    "namedtuple", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle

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

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, desc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Python API and Object Model

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Store and Purchases

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPos, rotateYPR, shadowModelYOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._addEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Detection and Visibility, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._delEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Detection and Visibility, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._getModelHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._onVehicleRefreshed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._resetVehicleModelTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle._setVehicleModelTransform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle.appearance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle.isVehicleLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle.setSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle.updateVehicleCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### PlatoonTank.ClientSelectableCameraVehicle.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ClientSelectableCameraVehicle"
}

### PlatoonTank.ColliderTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.EVENT_BUS_SCOPE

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

### PlatoonTank.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.HangarVehicleAppearance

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

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorLocation, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorHelper, defaultYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Resources and Configuration

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, normal, tankPartIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction, up, slotDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId, defaultYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildInd, outfit, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attachment, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, clanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateReason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildInd, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Resources and Configuration

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc, vState, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__setupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildIdx, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__startBuild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc, vState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId, newAnchorHelper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankPartsToUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._cameraPartsIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._connectCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._getActiveOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._getColliderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._initDirtComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dirtComponent, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._recreateLinks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._reloadColliderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._requestClanDBIDForStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance._reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.compoundModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.computeFullVehicleLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.computeVehicleHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.computeVehicleLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.fakeShadowDefinedInHullTexture

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.fashion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.fashions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.getVehicleCentralPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.isCompositionReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.isDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.loadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.modelsSetParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.outfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.recreate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.recreateRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newOutfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.refresh

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.rotateGunForAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunPitchAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.rotateGunToDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.rotateTurretForAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.setCompositionReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ready)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.slotPrefabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.typeDescriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.updateAttachments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevAttachments)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.updateCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization

### PlatoonTank.HangarVehicleAppearance.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.HangarVehicleAppearance.vehicleStickers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage

### PlatoonTank.ICustomizationService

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

### PlatoonTank.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### PlatoonTank.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### PlatoonTank.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### PlatoonTank.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### PlatoonTank.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives, Progression and Economy

### PlatoonTank.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### PlatoonTank.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives, Progression and Economy

### PlatoonTank.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### PlatoonTank.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### PlatoonTank.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### PlatoonTank.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace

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

### PlatoonTank.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### PlatoonTank.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### PlatoonTank.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### PlatoonTank.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage

### PlatoonTank.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### PlatoonTank.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

### PlatoonTank.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### PlatoonTank.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### PlatoonTank.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### PlatoonTank.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### PlatoonTank.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### PlatoonTank.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### PlatoonTank.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### PlatoonTank.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### PlatoonTank.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### PlatoonTank.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### PlatoonTank.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Missions and Objectives

### PlatoonTank.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### PlatoonTank.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### PlatoonTank.ModelStates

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

### PlatoonTank.PlatoonTank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PlatoonTank__getVehicleDescriptorByIntCD", 
    "_PlatoonTank__onPlatoonTankRemove", 
    "_createAppearance", 
    "_hangarSpace", 
    "_onVehicleDestroy", 
    "_onVehicleLoaded", 
    "_platoonCtrl", 
    "_setVisible", 
    "_settingsCore", 
    "_updatePlatoonTank", 
    "getStFrags", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "recreateVehicle", 
    "setEnable"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTank._PlatoonTank__getVehicleDescriptorByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

### PlatoonTank.PlatoonTank._PlatoonTank__onPlatoonTankRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTank._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### PlatoonTank.PlatoonTank._onVehicleDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### PlatoonTank.PlatoonTank._onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTank._setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTank._updatePlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updatedTankInfoDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTank.getStFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTank.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTank.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTank.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### PlatoonTank.PlatoonTank.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTank.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTank"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTankInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PlatoonTankInfo(canDisplayModel, vehCompDescr, vehOutfitCD, seasonType, marksOnGun, clanDBID, playerName, stFrags)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "canDisplayModel", 
    "clanDBID", 
    "marksOnGun", 
    "playerName", 
    "seasonType", 
    "stFrags", 
    "vehCompDescr", 
    "vehOutfitCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### PlatoonTank.PlatoonTankInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTankInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PlatoonTankInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTankInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PlatoonTankInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTankInfo.canDisplayModel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PlatoonTank.PlatoonTankInfo.clanDBID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### PlatoonTank.PlatoonTankInfo.marksOnGun

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTankInfo.playerName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTankInfo.seasonType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTankInfo.stFrags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTankInfo.vehCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.PlatoonTankInfo.vehOutfitCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PlatoonTank.PlatoonTankInfo"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank.SeasonType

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

### PlatoonTank.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank.SeasonType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### PlatoonTank.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### PlatoonTank._PlatoonTankAppearance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_c11nService", 
    "_getActiveOutfit", 
    "_getColliderType", 
    "_getGunPitch", 
    "_getThisVehicleDossierInsigniaRank", 
    "_getTurretYaw", 
    "_reloadColliderType", 
    "_requestClanDBIDForStickers", 
    "updateTankInfo"
  ], 
  "bases": [
    "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### PlatoonTank._PlatoonTankAppearance._getActiveOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### PlatoonTank._PlatoonTankAppearance._getColliderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### PlatoonTank._PlatoonTankAppearance._getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### PlatoonTank._PlatoonTankAppearance._getThisVehicleDossierInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### PlatoonTank._PlatoonTankAppearance._getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Turrets and Guns

### PlatoonTank._PlatoonTankAppearance._reloadColliderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### PlatoonTank._PlatoonTankAppearance._requestClanDBIDForStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Vehicle Customization, Equipment and Consumables, Missions and Objectives

### PlatoonTank._PlatoonTankAppearance.updateTankInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PlatoonTank._PlatoonTankAppearance"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### PlatoonTank._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### PlatoonTank.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- PlatoonTank.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.buyItems (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.setDOFenabled (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.fini (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.createCtx (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.destroyCtx (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getCamouflages (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.resetHighlighting (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.closeCustomization (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getStyles (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.init (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.showCustomization (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getPaints (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.selectRegions (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getItems (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.stopHighlighter (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_PROPERTY** -> PlatoonTank.ICustomizationService.isOver3dScene (Runtime property descriptor)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getHightlighter (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getAnchorParams (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.startHighlighter (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getSelectionMode (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.setDOFparams (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_PROPERTY** -> PlatoonTank.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getItemByID (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.isRegionSelected (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getCtx (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.highlightRegions (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.getItemByCD (Runtime class dictionary)
- PlatoonTank.ICustomizationService - **DECLARES_METHOD** -> PlatoonTank.ICustomizationService.sellItem (Runtime class dictionary)
- PlatoonTank.ModelStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PlatoonTank - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- PlatoonTank.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- PlatoonTank - **IMPORTS** -> vehicle_systems.camouflages (Runtime module namespace reference)
- PlatoonTank.PlatoonTankInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- PlatoonTank.PlatoonTankInfo - **DECLARES_PROPERTY** -> PlatoonTank.PlatoonTankInfo.marksOnGun (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo - **DECLARES_METHOD** -> PlatoonTank.PlatoonTankInfo._make (Runtime class dictionary)
- PlatoonTank.PlatoonTankInfo - **DECLARES_PROPERTY** -> PlatoonTank.PlatoonTankInfo.vehOutfitCD (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo - **DECLARES_METHOD** -> PlatoonTank.PlatoonTankInfo._replace (Runtime class dictionary)
- PlatoonTank.PlatoonTankInfo - **DECLARES_METHOD** -> PlatoonTank.PlatoonTankInfo._asdict (Runtime class dictionary)
- PlatoonTank.PlatoonTankInfo - **DECLARES_PROPERTY** -> PlatoonTank.PlatoonTankInfo.stFrags (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo - **DECLARES_PROPERTY** -> PlatoonTank.PlatoonTankInfo.playerName (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo - **DECLARES_PROPERTY** -> PlatoonTank.PlatoonTankInfo.canDisplayModel (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo - **DECLARES_PROPERTY** -> PlatoonTank.PlatoonTankInfo.clanDBID (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo - **DECLARES_PROPERTY** -> PlatoonTank.PlatoonTankInfo.seasonType (Runtime property descriptor)
- PlatoonTank.PlatoonTankInfo - **DECLARES_PROPERTY** -> PlatoonTank.PlatoonTankInfo.vehCompDescr (Runtime property descriptor)
- PlatoonTank - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- PlatoonTank._PlatoonTankAppearance - **INHERITS** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance (Runtime class __bases__)
- PlatoonTank._PlatoonTankAppearance - **DECLARES_METHOD** -> PlatoonTank._PlatoonTankAppearance._getGunPitch (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance - **DECLARES_METHOD** -> PlatoonTank._PlatoonTankAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance - **DECLARES_METHOD** -> PlatoonTank._PlatoonTankAppearance.updateTankInfo (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance - **DECLARES_METHOD** -> PlatoonTank._PlatoonTankAppearance._reloadColliderType (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance - **DECLARES_METHOD** -> PlatoonTank._PlatoonTankAppearance._getActiveOutfit (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance - **DECLARES_METHOD** -> PlatoonTank._PlatoonTankAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance - **DECLARES_METHOD** -> PlatoonTank._PlatoonTankAppearance._getTurretYaw (Runtime class dictionary)
- PlatoonTank._PlatoonTankAppearance - **DECLARES_METHOD** -> PlatoonTank._PlatoonTankAppearance._getColliderType (Runtime class dictionary)
- PlatoonTank.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PlatoonTank.SeasonType - **DECLARES_METHOD** -> PlatoonTank.SeasonType.fromArenaKind (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.clearStorages (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_PROPERTY** -> PlatoonTank.ISettingsCore.isReady (Runtime property descriptor)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.revertSettings (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.applySetting (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.fini (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.applyStorages (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_PROPERTY** -> PlatoonTank.ISettingsCore.interfaceScale (Runtime property descriptor)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.packSettings (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.isSettingChanged (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.clear (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_PROPERTY** -> PlatoonTank.ISettingsCore.serverSettings (Runtime property descriptor)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.init (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.previewSetting (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.getSetting (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.getApplyMethod (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_PROPERTY** -> PlatoonTank.ISettingsCore.storages (Runtime property descriptor)
- PlatoonTank.ISettingsCore - **DECLARES_PROPERTY** -> PlatoonTank.ISettingsCore.options (Runtime property descriptor)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.applySettings (Runtime class dictionary)
- PlatoonTank.ISettingsCore - **DECLARES_METHOD** -> PlatoonTank.ISettingsCore.confirmChanges (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **INHERITS** -> ClientSelectableCameraObject.ClientSelectableCameraObject (Runtime class __bases__)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle.recreateVehicle (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._delEdgeDetect (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._setVehicleModelTransform (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle.updateVehicleCustomization (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle.removeVehicle (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._addEdgeDetect (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle.updateVehicleDescriptor (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle.prerequisites (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle.onEnterWorld (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._resetVehicleModelTransform (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle.onLeaveWorld (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_PROPERTY** -> PlatoonTank.ClientSelectableCameraVehicle.appearance (Runtime property descriptor)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._onVehicleLoaded (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_PROPERTY** -> PlatoonTank.ClientSelectableCameraVehicle.isVehicleLoaded (Runtime property descriptor)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._createAppearance (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._getModelHeight (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle.setSelectable (Runtime class dictionary)
- PlatoonTank.ClientSelectableCameraVehicle - **DECLARES_METHOD** -> PlatoonTank.ClientSelectableCameraVehicle._onVehicleRefreshed (Runtime class dictionary)
- PlatoonTank - **IMPORTS** -> logging (Runtime module namespace reference)
- PlatoonTank.PlatoonTank - **INHERITS** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank.onMouseClick (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank.recreateVehicle (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank._onVehicleDestroy (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank._setVisible (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank._PlatoonTank__onPlatoonTankRemove (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank.onEnterWorld (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank.setEnable (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank._PlatoonTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank._updatePlatoonTank (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank._createAppearance (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank._onVehicleLoaded (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank.onLeaveWorld (Runtime class dictionary)
- PlatoonTank.PlatoonTank - **DECLARES_METHOD** -> PlatoonTank.PlatoonTank.getStFrags (Runtime class dictionary)
- PlatoonTank - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- PlatoonTank - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- PlatoonTank.HangarVehicleAppearance - **INHERITS** -> cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.isReady (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.onActivate (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.updateAnchorsParams (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.recreate (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.loadState (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.isLoaded (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.setCompositionReady (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.rotateTurretForAnchor (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._getColliderType (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._reloadColliderType (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.recreateRequired (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._getActiveOutfit (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._reset (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._getTurretYaw (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.isDestroyed (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.computeVehicleHeight (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.compoundModel (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance._cameraPartsIdx (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._recreateLinks (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__setupModel (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.updateAttachments (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._connectCollider (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.getAnchorParams (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.getVehicleCentralPoint (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.computeVehicleLength (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.remove (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.isCompositionReady (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.rotateGunToDefault (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._initDirtComponent (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.fashion (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.attachments (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.getCentralPointForArea (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.vehicleState (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.refresh (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.typeDescriptor (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.vehicleStickers (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.fakeShadowDefinedInHullTexture (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.id (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.collisions (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.slotPrefabs (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.destroy (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.computeFullVehicleLength (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.updateCustomization (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.rotateGunForAngle (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance.getGunPitch (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.outfit (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__startBuild (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__reload (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._getGunPitch (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.modelsSetParams (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.filter (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization (Runtime class dictionary)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_PROPERTY** -> PlatoonTank.HangarVehicleAppearance.fashions (Runtime property descriptor)
- PlatoonTank.HangarVehicleAppearance - **DECLARES_METHOD** -> PlatoonTank.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor (Runtime class dictionary)
- PlatoonTank - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- PlatoonTank.ColliderTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PlatoonTank - **IMPORTS** -> math (Runtime module namespace reference)
- PlatoonTank.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.getAnchorParams (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.isModelLoaded (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.removeVehicle (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.visibilityMask (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.space (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.init (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.refreshSpace (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.destroy (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.isPremium (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.spaceInited (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.spaceID (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.spacePath (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.spaceLoading (Runtime class dictionary)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.inited (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_PROPERTY** -> PlatoonTank.IHangarSpace.videoCameraController (Runtime property descriptor)
- PlatoonTank.IHangarSpace - **DECLARES_METHOD** -> PlatoonTank.IHangarSpace.updateVehicle (Runtime class dictionary)
- PlatoonTank - **IMPORTS** -> typing (Runtime module namespace reference)
- PlatoonTank.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.isInCoolDown (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getPrbEntity (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.isInSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getSquadManStates (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.canStartSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.cancelSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.createPlatoon (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.destroyUI (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.leavePlatoon (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.isInQueue (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.startSearch (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getChannelController (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getPopoverParams (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.setPopoverParams (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.isInPlatoon (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getPermissions (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getFunctionalState (Runtime class dictionary)
- PlatoonTank.IPlatoonController - **DECLARES_METHOD** -> PlatoonTank.IPlatoonController.getQueueType (Runtime class dictionary)
- PlatoonTank.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)