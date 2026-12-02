# fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view
- **Objects:** 83
- **Updated:** 2026-12-02 10:59:20

## Objects

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/feature/prime_time_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunRandomPrimeTimeView", 
    "FunRandomServerPresenter", 
    "FunSubModeHolder", 
    "IConnectionManager", 
    "PREBATTLE_ACTION_NAME", 
    "R", 
    "RankedPrimeTimeMeta", 
    "ServerListItemPresenter", 
    "absolute_import", 
    "backport", 
    "cmp", 
    "dependency", 
    "filterHoldingSubModeUpdates", 
    "hasHoldingSubMode", 
    "makeServerString"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_RES_ROOT", 
    "_clearView", 
    "_dispose", 
    "_getController", 
    "_getPrbActionName", 
    "_getPrbForcedActionName", 
    "_getServerText", 
    "_initView", 
    "_isAlertBGVisible", 
    "_onControllerUpdated", 
    "_serverPresenterClass", 
    "_startControllerListening", 
    "_stopControllerListening"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RankedPrimeTimeMeta.RankedPrimeTimeMeta", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._RES_ROOT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

**Additional Topics:** XML and Game Configuration

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._clearView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesHolder, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._getPrbActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._getPrbForcedActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._getServerText

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._initView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesHolder, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._isAlertBGVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._onControllerUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesHolder, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._serverPresenterClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._startControllerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._stopControllerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomServerPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RES_ROOT", 
    "_compare", 
    "_connectionMgr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomServerPresenter._RES_ROOT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomServerPresenter"
}

**Additional Topics:** XML and Game Configuration

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomServerPresenter._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomServerPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "catchSubMode", 
    "getHoldingSubMode", 
    "releaseSubMode"
  ], 
  "bases": [
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder.catchSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder.getHoldingSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder.releaseSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager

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

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.PREBATTLE_ACTION_NAME"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.R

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

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.RankedPrimeTimeMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setBackgroundSourceS", 
    "as_setHeaderDataS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.RankedPrimeTimeMeta.as_setBackgroundSourceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.RankedPrimeTimeMeta"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.RankedPrimeTimeMeta.as_setHeaderDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.RankedPrimeTimeMeta"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter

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

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter._buildTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter._getIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.deltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getPeripheryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getPingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getPingValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getShortName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.invalidatePingData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.statusDeltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter"
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.filterHoldingSubModeUpdates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.hasHoldingSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.makeServerString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **INHERITS** -> gui.Scaleform.daapi.view.meta.RankedPrimeTimeMeta.RankedPrimeTimeMeta (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModeHolder (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._RES_ROOT (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._getPrbForcedActionName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._isAlertBGVisible (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._serverPresenterClass (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._clearView (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._getServerText (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._onControllerUpdated (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._dispose (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._initView (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._startControllerListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._stopControllerListening (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._getController (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomPrimeTimeView._getPrbActionName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.asDict (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getPingStatus (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getShortName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getTimeLeft (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.statusDeltaFormatter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getPingValue (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.invalidatePingData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.deltaFormatter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.isActive (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter._getIsAvailable (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter._buildTooltip (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.isEnabled (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter._compare (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getPeripheryID (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.isAvailable (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.ServerListItemPresenter.getName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder.catchSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder.releaseSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunSubModeHolder.getHoldingSubMode (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.RankedPrimeTimeMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.RankedPrimeTimeMeta - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.RankedPrimeTimeMeta.as_setHeaderDataS (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.RankedPrimeTimeMeta - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.RankedPrimeTimeMeta.as_setBackgroundSourceS (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.isConnected (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.serverUserName (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.areaID (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.loginName (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.disconnect (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.url (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.availableHosts (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.databaseID (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.peripheryID (Runtime property descriptor)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.IConnectionManager.isStandalone (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomServerPresenter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomServerPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomServerPresenter._RES_ROOT (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomServerPresenter - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.lobby.feature.prime_time_view.FunRandomServerPresenter._compare (Runtime class dictionary)