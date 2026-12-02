# gui.Scaleform.daapi.view.lobby.prime_time_view_base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.prime_time_view_base
- **Objects:** 127
- **Updated:** 2026-12-02 11:01:43

## Objects

### gui.Scaleform.daapi.view.lobby.prime_time_view_base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "HOST_AVAILABILITY", 
    "IConnectionManager", 
    "IPreQueueListener", 
    "IReloginController", 
    "LobbySubView", 
    "Notifiable", 
    "PeriodicNotifier", 
    "PrbAction", 
    "PrimeTimeMeta", 
    "PrimeTimeStatus", 
    "PrimeTimeViewBase", 
    "PrimeTimesServersDataProvider", 
    "R", 
    "REQUEST_RATE", 
    "ServerListItemPresenter", 
    "StubPresenterClass", 
    "_PING_MAX_VALUE", 
    "_emptyFmt", 
    "absolute_import", 
    "actions", 
    "adisp_process", 
    "backport", 
    "constants", 
    "dependency", 
    "event_dispatcher", 
    "g_preDefinedHosts", 
    "makePingStatusIcon", 
    "makeServerString", 
    "text_styles", 
    "time", 
    "time_utils", 
    "total_ordering", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.HOST_AVAILABILITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager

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

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPreQueueSettingsChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onPreQueueSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController.doRelogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "apply", 
    "as_getServersDPS", 
    "as_setDataS", 
    "closeView", 
    "selectServer"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.as_getServersDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.selectServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_PrimeTimeViewBase__buildDataProvider", 
    "_PrimeTimeViewBase__buildServersList", 
    "_PrimeTimeViewBase__close", 
    "_PrimeTimeViewBase__continue", 
    "_PrimeTimeViewBase__getExtraSteps", 
    "_PrimeTimeViewBase__getInfoUpdatePeriod", 
    "_PrimeTimeViewBase__invalidateServersPing", 
    "_PrimeTimeViewBase__onNotifierTriggered", 
    "_PrimeTimeViewBase__onServersUpdate", 
    "_PrimeTimeViewBase__tryGoToHangar", 
    "_PrimeTimeViewBase__updateSelectedServer", 
    "_PrimeTimeViewBase__updateSelectedServerData", 
    "_PrimeTimeViewBase__updateServersDP", 
    "_PrimeTimeViewBase__updateServersList", 
    "_RES_ROOT", 
    "_clearView", 
    "_connectionMgr", 
    "_dispose", 
    "_getActualServers", 
    "_getController", 
    "_getPrbActionName", 
    "_getPrbForcedActionName", 
    "_getServerText", 
    "_getStatusText", 
    "_getTimeText", 
    "_getWarningIcon", 
    "_hasAvailableServers", 
    "_initView", 
    "_isAlertBGVisible", 
    "_onControllerUpdated", 
    "_populate", 
    "_prepareData", 
    "_reloginController", 
    "_serverPresenterClass", 
    "_startControllerListening", 
    "_stopControllerListening", 
    "apply", 
    "closeView", 
    "selectServer"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__buildDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__buildServersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__continue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__getExtraSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__getInfoUpdatePeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__invalidateServersPing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__onNotifierTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__onServersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__tryGoToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateServersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateServersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._clearView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getActualServers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getPrbActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getPrbForcedActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getServerText

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getStatusText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getTimeText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getWarningIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._hasAvailableServers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._initView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._isAlertBGVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._onControllerUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._prepareData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverList, serverInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._serverPresenterClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._startControllerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._stopControllerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.selectServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PrimeTimesServersDataProvider__getMaxPrimeTimes", 
    "_makeVO", 
    "getDefaultSelectedServer", 
    "updatePrimeTimes"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider._PrimeTimesServersDataProvider__getMaxPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider.getDefaultSelectedServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serversList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider.updatePrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, primeTimesForDay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.REQUEST_RATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALWAYS", 
    "NEVER", 
    "ON_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_RES_ROOT", 
    "_ServerListItemPresenter__getPrimeTimeStatus", 
    "_ServerListItemPresenter__invalidatePrimeTimeStatus", 
    "_buildTooltip", 
    "_compare", 
    "_getIsAvailable", 
    "asDict", 
    "deltaFormatter", 
    "getName", 
    "getPeripheryID", 
    "getPingStatus", 
    "getPingValue", 
    "getShortName", 
    "getTimeLeft", 
    "invalidatePingData", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "statusDeltaFormatter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._buildTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._getIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.deltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPeripheryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPingValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getShortName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.invalidatePingData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.statusDeltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildTooltip"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
  ]
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass._buildTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base._PING_MAX_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

999

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base._emptyFmt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.g_preDefinedHosts

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.long"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.makePingStatusIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.makeServerString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prime_time_view_base.total_ordering

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getShortName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.statusDeltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPingValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.invalidatePingData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.deltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._getIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getPeripheryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **IMPORTS** -> time (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._isAlertBGVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.selectServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getServerText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._onControllerUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__tryGoToHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._stopControllerListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateServersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__buildServersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._serverPresenterClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__onNotifierTriggered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__buildDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__invalidateServersPing (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getActualServers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__continue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getStatusText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getPrbForcedActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__getExtraSteps (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__onServersUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getTimeText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__getInfoUpdatePeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._startControllerListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getPrbActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateServersDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._getWarningIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._prepareData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._clearView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._hasAvailableServers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._initView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase._PrimeTimeViewBase__updateSelectedServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onPreQueueSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onEnqueueError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onEnqueued (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onArenaJoinFailure (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onKickedFromArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onKickedFromQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IPreQueueListener.onDequeued (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **IMPORTS** -> gui.shared.actions (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass - **INHERITS** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.StubPresenterClass._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider.getDefaultSelectedServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider.updatePrimeTimes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimesServersDataProvider._PrimeTimesServersDataProvider__getMaxPrimeTimes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.HOST_AVAILABILITY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.startNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.addNotificators (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.clearNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.stopNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.Notifiable.addNotificator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.as_getServersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeMeta.selectServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController.doRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.IReloginController.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.REQUEST_RATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)