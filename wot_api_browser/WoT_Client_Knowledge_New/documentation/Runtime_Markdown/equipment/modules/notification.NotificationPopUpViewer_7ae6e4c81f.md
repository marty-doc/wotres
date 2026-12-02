# notification.NotificationPopUpViewer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/notification.NotificationPopUpViewer
- **Objects:** 122
- **Updated:** 2026-12-02 11:22:06

## Objects

### notification.NotificationPopUpViewer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/NotificationPopUpViewer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BaseNotificationView", 
    "IConnectionManager", 
    "IHangarSpace", 
    "Milestones", 
    "NOTIFICATION_STATE", 
    "NotificationGroup", 
    "NotificationMVC", 
    "NotificationPopUpViewer", 
    "NotificationPopUpViewerMeta", 
    "NotificationPriorityLevel", 
    "TYPE_CHECKING", 
    "TimeFormatter", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "dynamicNotificationRegister", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_settings", 
    "logging"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.BaseNotificationView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getFlashID", 
    "_getNotificationID", 
    "cleanUp", 
    "setModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.BaseNotificationView._getFlashID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.BaseNotificationView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.BaseNotificationView._getNotificationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.BaseNotificationView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.BaseNotificationView.cleanUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.BaseNotificationView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.BaseNotificationView.setModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.BaseNotificationView"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Graphics and Rendering

### notification.NotificationPopUpViewer.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace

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

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### notification.NotificationPopUpViewer.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, User Interface

### notification.NotificationPopUpViewer.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Store and Purchases

### notification.NotificationPopUpViewer.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Vehicles

### notification.NotificationPopUpViewer.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Store and Purchases

### notification.NotificationPopUpViewer.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Vehicles

### notification.NotificationPopUpViewer.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Vehicles

### notification.NotificationPopUpViewer.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Vehicles

### notification.NotificationPopUpViewer.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Vehicles

### notification.NotificationPopUpViewer.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Vehicles

### notification.NotificationPopUpViewer.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Vehicles

### notification.NotificationPopUpViewer.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Python API and Object Model

### notification.NotificationPopUpViewer.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Vehicles

### notification.NotificationPopUpViewer.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### notification.NotificationPopUpViewer.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationPopUpViewer.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationPopUpViewer.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.Milestones"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NOTIFICATION_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LIST", 
    "POPUPS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_NotificationPopUpViewer__allAlertsMessageCloseHandler", 
    "_NotificationPopUpViewer__connectionMgr", 
    "_NotificationPopUpViewer__displayStateChangeHandler", 
    "_NotificationPopUpViewer__getPopUpVO", 
    "_NotificationPopUpViewer__hangarSpace", 
    "_NotificationPopUpViewer__incrementOrDecrementNotifiedMessagesCount", 
    "_NotificationPopUpViewer__isLocked", 
    "_NotificationPopUpViewer__onLockPopUpMessages", 
    "_NotificationPopUpViewer__onNotificationReceived", 
    "_NotificationPopUpViewer__onNotificationRemoved", 
    "_NotificationPopUpViewer__onNotificationUpdated", 
    "_NotificationPopUpViewer__onPopUpPaddingChanged", 
    "_NotificationPopUpViewer__onUnlockPopUpMessages", 
    "_NotificationPopUpViewer__sendMessageForDisplay", 
    "_NotificationPopUpViewer__showAlertMessage", 
    "_NotificationPopUpViewer__showMessagesFromQueue", 
    "_NotificationPopUpViewer__startNotifications", 
    "_dispose", 
    "_getSettings", 
    "_onLoadingMilestoneReached", 
    "_populate", 
    "getMessageActualTime", 
    "onClickAction", 
    "onMessageHidden", 
    "registerGFNotification", 
    "setListClear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.NotificationPopUpViewerMeta.NotificationPopUpViewerMeta", 
    "notification.BaseNotificationView.BaseNotificationView"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__allAlertsMessageCloseHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__displayStateChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldState, newState, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__getPopUpVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__incrementOrDecrementNotifiedMessagesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onLockPopUpMessages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, groupID, countOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification, isStateChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onPopUpPaddingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onUnlockPopUpMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__sendMessageForDisplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__showAlertMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__showMessagesFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__startNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### notification.NotificationPopUpViewer.NotificationPopUpViewer._onLoadingMilestoneReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, milestoneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer.getMessageActualTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer.onClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer.onMessageHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, byTimeout, wasNotified, typeID, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer.registerGFNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, gfViewName, isPopUp, linkageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewer.setListClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewer"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "as_appendMessageS", 
    "as_hasPopUpIndexS", 
    "as_initInfoS", 
    "as_removeAllMessagesS", 
    "as_removeMessageS", 
    "as_setViewPaddingS", 
    "as_updateMessageS", 
    "getMessageActualTime", 
    "onClickAction", 
    "onMessageHidden", 
    "registerGFNotification", 
    "setListClear"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_appendMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_hasPopUpIndexS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_initInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxMessagessCount, padding)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_removeAllMessagesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_removeMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_setViewPaddingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled, paddingX, paddingY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_updateMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.getMessageActualTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.onClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.onMessageHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, byTimeout, wasNotified, typeID, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.registerGFNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, gfViewName, isPopUp, linkageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.setListClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPopUpViewerMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationPopUpViewer.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

### notification.NotificationPopUpViewer.dynamicNotificationRegister

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, component, alias, gfViewName, isPopUp, linkageData, onDone)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationPopUpViewer.g_playerEvents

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

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

## Relationships

- notification.NotificationPopUpViewer.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- notification.NotificationPopUpViewer.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- notification.NotificationPopUpViewer.Milestones - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.Milestones._member_type_ (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **INHERITS** -> gui.Scaleform.daapi.view.meta.NotificationPopUpViewerMeta.NotificationPopUpViewerMeta (Runtime class __bases__)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **INHERITS** -> notification.BaseNotificationView.BaseNotificationView (Runtime class __bases__)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__allAlertsMessageCloseHandler (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__startNotifications (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationUpdated (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._getSettings (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationReceived (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer.registerGFNotification (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._populate (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._dispose (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__showMessagesFromQueue (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onUnlockPopUpMessages (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onNotificationRemoved (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__displayStateChangeHandler (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__isLocked (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer.onMessageHidden (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer.getMessageActualTime (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__sendMessageForDisplay (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer.onClickAction (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onLockPopUpMessages (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__onPopUpPaddingChanged (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__showAlertMessage (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__getPopUpVO (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer.setListClear (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._onLoadingMilestoneReached (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewer - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewer._NotificationPopUpViewer__incrementOrDecrementNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationPopUpViewer.NOTIFICATION_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.initiateConnection (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.isConnected (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.serverUserName (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.setLastLogin (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.connectionMethod (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.isDisconnected (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.areaID (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.loginName (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.disconnect (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.url (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.lastLoginName (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.availableHosts (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.databaseID (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IConnectionManager.peripheryID (Runtime property descriptor)
- notification.NotificationPopUpViewer.IConnectionManager - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IConnectionManager.isStandalone (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.getAnchorParams (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.isModelLoaded (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.removeVehicle (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.visibilityMask (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.space (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.init (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.refreshSpace (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.destroy (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.isPremium (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.spaceInited (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.spaceID (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.spacePath (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.spaceLoading (Runtime class dictionary)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.inited (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_PROPERTY** -> notification.NotificationPopUpViewer.IHangarSpace.videoCameraController (Runtime property descriptor)
- notification.NotificationPopUpViewer.IHangarSpace - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.IHangarSpace.updateVehicle (Runtime class dictionary)
- notification.NotificationPopUpViewer - **IMPORTS** -> logging (Runtime module namespace reference)
- notification.NotificationPopUpViewer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_initInfoS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.onMessageHidden (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.getMessageActualTime (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_removeAllMessagesS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_removeMessageS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_hasPopUpIndexS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.registerGFNotification (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.onClickAction (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_appendMessageS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_updateMessageS (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.setListClear (Runtime class dictionary)
- notification.NotificationPopUpViewer.NotificationPopUpViewerMeta - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPopUpViewerMeta.as_setViewPaddingS (Runtime class dictionary)
- notification.NotificationPopUpViewer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- notification.NotificationPopUpViewer.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.NotificationPriorityLevel - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- notification.NotificationPopUpViewer - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- notification.NotificationPopUpViewer.BaseNotificationView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationPopUpViewer.BaseNotificationView - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.BaseNotificationView.cleanUp (Runtime class dictionary)
- notification.NotificationPopUpViewer.BaseNotificationView - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.BaseNotificationView.setModel (Runtime class dictionary)
- notification.NotificationPopUpViewer.BaseNotificationView - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.BaseNotificationView._getNotificationID (Runtime class dictionary)
- notification.NotificationPopUpViewer.BaseNotificationView - **DECLARES_METHOD** -> notification.NotificationPopUpViewer.BaseNotificationView._getFlashID (Runtime class dictionary)
- notification.NotificationPopUpViewer - **IMPORTS** -> notification.NotificationMVC (Runtime module namespace reference)