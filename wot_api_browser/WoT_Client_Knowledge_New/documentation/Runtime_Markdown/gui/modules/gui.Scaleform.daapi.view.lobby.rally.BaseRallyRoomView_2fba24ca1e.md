# gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView
- **Objects:** 178
- **Updated:** 2026-12-02 11:01:47

## Objects

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyRoomView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "AssignUnitCtx", 
    "BaseRallyRoomView", 
    "BaseRallyRoomViewMeta", 
    "CACHE_SYNC_REASON", 
    "CTRL_ENTITY_TYPE", 
    "CYBERSPORT", 
    "CYBER_SPORT_ALIASES", 
    "ChangeCommentUnitCtx", 
    "ChangeOpenedUnitCtx", 
    "CloseSlotUnitCtx", 
    "EVENT_BUS_SCOPE", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "KickPlayerUnitCtx", 
    "LOG_DEBUG", 
    "LockUnitCtx", 
    "MESSENGER_VIEW_ALIAS", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_ALIASES", 
    "REQUEST_TYPE", 
    "REQ_CRITERIA", 
    "RosterSlotCtx", 
    "SFViewLoadParams", 
    "SetRostersSlotsUnitCtx", 
    "SetVehicleUnitCtx", 
    "UNIT_SLOT", 
    "WindowLayer", 
    "absolute_import", 
    "account_helpers", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_currentVehicle", 
    "g_messengerEvents", 
    "i18n", 
    "iterVehTypeCDsInNationGroup", 
    "text_styles", 
    "vo_converters"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AssignUnitCtx__pID", 
    "_AssignUnitCtx__slotIdx", 
    "getPlayerID", 
    "getRequestType", 
    "getSlotIdx", 
    "isRemove"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.isRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "_BaseRallyRoomView__getRosterSlotCtx", 
    "_BaseRallyRoomView__handleCurrentVehicleChanged", 
    "_BaseRallyRoomView__onVehicleSelectHandler", 
    "_BaseRallyRoomView__setMemberStatus", 
    "_chooseVehicleRequest", 
    "_closeSendInvitesWindow", 
    "_destroyRelatedView", 
    "_dispose", 
    "_getVehicleSelectorDescription", 
    "_getVehicleSelectorVehicles", 
    "_onCacheResync", 
    "_onUserActionReceived", 
    "_onUsersReceived", 
    "_populate", 
    "_selectVehicles", 
    "_setActionButtonState", 
    "_updateMembersData", 
    "_updateRallyData", 
    "_updateVehiclesLabel", 
    "assignSlotRequest", 
    "chooseVehicleRequest", 
    "editDescriptionRequest", 
    "getAvailableSlots", 
    "getCoolDownRequests", 
    "ignoreUserRequest", 
    "initCandidatesDP", 
    "inviteFriendRequest", 
    "isPlayerInSlot", 
    "isPlayerInUnit", 
    "isPlayerReady", 
    "itemsCache", 
    "leaveSlotRequest", 
    "onSlotsHighlihgtingNeed", 
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "rebuildCandidatesDP", 
    "requestToAssign", 
    "requestToChangeComment", 
    "requestToCloseSlot", 
    "requestToKickUser", 
    "requestToLock", 
    "requestToOpen", 
    "requestToUnassign", 
    "requestToUpdateRoster", 
    "sendRequest", 
    "setData", 
    "showFAQWindow", 
    "startListening", 
    "stopListening", 
    "toggleReadyStateRequest"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseRallyRoomViewMeta.BaseRallyRoomViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__getRosterSlotCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__handleCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__onVehicleSelectHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__setMemberStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._chooseVehicleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelsRange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._closeSendInvitesWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._destroyRelatedView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, container, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._getVehicleSelectorDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._getVehicleSelectorVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onUsersReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._selectVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._setActionButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateMembersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateRallyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateVehiclesLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minVal, maxVal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.assignSlotRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, playerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.chooseVehicleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.editDescriptionRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.getAvailableSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.getCoolDownRequests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.ignoreUserRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.initCandidatesDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.inviteFriendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

**Additional Topics:** Social Features and Communication

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerInSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerInUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.leaveSlotRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onSlotsHighlihgtingNeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitCurfewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerBecomeCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerEnterOrLeaveArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerOnlineStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerRolesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, pPermissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitRejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.rebuildCandidatesDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToAssign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToCloseSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToKickUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToUnassign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToUpdateRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.showFAQWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.toggleReadyStateRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "as_getCandidatesDPS", 
    "as_highlightSlotsS", 
    "as_setActionButtonStateS", 
    "as_setCommentS", 
    "as_setMemberOfflineS", 
    "as_setMemberStatusS", 
    "as_setMemberVehicleS", 
    "as_setMembersS", 
    "as_setVehiclesTitleS", 
    "as_updateRallyS", 
    "assignSlotRequest", 
    "chooseVehicleRequest", 
    "editDescriptionRequest", 
    "ignoreUserRequest", 
    "inviteFriendRequest", 
    "leaveSlotRequest", 
    "onSlotsHighlihgtingNeed", 
    "showFAQWindow", 
    "toggleReadyStateRequest"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_getCandidatesDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_highlightSlotsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotsIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setActionButtonStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setCommentS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberOfflineS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, isOffline)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberVehicleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx, slotCost, veh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMembersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasRestrictions, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setVehiclesTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_updateRallyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rally)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.assignSlotRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, playerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.chooseVehicleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.editDescriptionRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.ignoreUserRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.inviteFriendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

**Additional Topics:** Social Features and Communication

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.leaveSlotRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.onSlotsHighlihgtingNeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.showFAQWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.toggleReadyStateRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CTRL_ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 235, 
  "attribute_names": [
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_NOTSELECTED", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_NOTVALID", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_VALID", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_TITLE", 
    "BUTTON_CHOOSEVEHICLES_SELECTED", 
    "BUTTON_MEDALLION_ADDSLOTSETTINGS", 
    "BUTTON_MEDALLION_AVAILABLEQUANTITY", 
    "BUTTON_MEDALLION_CHOOSEVEHICLE", 
    "CSANIMATION_APPLYBTN_LABEL", 
    "CSANIMATION_DESCRIPTION", 
    "CSANIMATION_HEADER", 
    "INTROVIEW_LEFTBLOCK_BTNLABEL", 
    "INTROVIEW_LEFTBLOCK_DESCR", 
    "INTROVIEW_LEFTBLOCK_HEADER", 
    "INTROVIEW_RIGHTBLOCK_BTNLABEL", 
    "INTROVIEW_RIGHTBLOCK_DESCR", 
    "INTROVIEW_RIGHTBLOCK_HEADER", 
    "INVITESANDREQUESTSWINDOW_ACCEPTED", 
    "INVITESANDREQUESTSWINDOW_CANCELLED", 
    "INVITESANDREQUESTSWINDOW_OFFICERDESCRIPTION", 
    "INVITESANDREQUESTSWINDOW_ONLYINVITESCHECKBOX", 
    "INVITESANDREQUESTSWINDOW_OWNERDESCRIPTION", 
    "INVITESANDREQUESTSWINDOW_PLAYERNAME", 
    "INVITESANDREQUESTSWINDOW_REJECTED", 
    "INVITESANDREQUESTSWINDOW_STATUS", 
    "INVITESANDREQUESTSWINDOW_TITLE", 
    "INVITESANDREQUESTSWINDOW_WINDOWTITLE", 
    "RALLYINFO_PROFILEBTN_LABEL", 
    "RESPAWN_CHATHEADER", 
    "RESPAWN_ENEMYTEAMSTATUS_HEADER", 
    "RESPAWN_ENEMYTEAMSTATUS_NOTREADY", 
    "RESPAWN_ENEMYTEAMSTATUS_READY", 
    "RESPAWN_FIGHT_LABEL", 
    "RESPAWN_FIGHT_STATUS_COMMANDER", 
    "RESPAWN_FIGHT_STATUS_PRIVATE", 
    "RESPAWN_STATUS_INFO", 
    "RESPAWN_STATUS_READY", 
    "RESPAWN_STATUS_WARNING", 
    "RESPAWN_TEAM_POINTS", 
    "RESPAWN_TEAM_TEAMMEMBERS", 
    "RESPAWN_TEAM_TEAMVEHICLESSTUB", 
    "SELECTEDFORMATION_JOINUNITSECTION_HEADER", 
    "SQUADWINDOW_WAITINGFORBATTLE", 
    "STATICFORMATIONSTATSVIEW_SEASONFILTER", 
    "TEXTLOADING_LOADING", 
    "UNITVIEW_HEADER", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CANCELLBL", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CTXSECONDS", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_HEADERTEXT", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_MAINTEXT", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_SUBMITLLBL", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_CANCELLBL", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_HEADERTEXT", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_MAINTEXT", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_SUBMITLLBL", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CANCELLBL", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CXTDNMMESSAGE", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_MAINTEXT", 
    "WINDOW_AUTOSEARCH_SEARCHENEMYRESPAWN_MAINTEXT", 
    "WINDOW_AUTOSEARCH_SEARCHENEMY_MAINTEXT", 
    "WINDOW_AUTOSEARCH_WAITINGPLAYERS_MAINTEXT", 
    "WINDOW_BACKBTNLBL", 
    "WINDOW_INTRO_AUTO_BTN", 
    "WINDOW_INTRO_AUTO_BTNLBL", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_DESCRIPTION_DISABLED", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_DESCRIPTION_ENABLED", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_TITLE", 
    "WINDOW_INTRO_AUTO_DESCRIPTION", 
    "WINDOW_INTRO_AUTO_TITLE", 
    "WINDOW_INTRO_AUTO_VEHICLELBL", 
    "WINDOW_INTRO_CREATE_BTN_ADDPLAYERS", 
    "WINDOW_INTRO_CREATE_BTN_ASSEMBLETEAM", 
    "WINDOW_INTRO_CREATE_BTN_JOINTEAM", 
    "WINDOW_INTRO_CREATE_BTN_LOOK", 
    "WINDOW_INTRO_CREATE_BTN_PRIVATE_SEESTAFF", 
    "WINDOW_INTRO_DESCRIPTION", 
    "WINDOW_INTRO_SEARCH_BTN", 
    "WINDOW_INTRO_SEARCH_DESCRIPTION", 
    "WINDOW_INTRO_SEARCH_TITLE", 
    "WINDOW_INTRO_TEAM_DESCRIPTION_CREATEBATTLEROOM", 
    "WINDOW_INTRO_TITLE", 
    "WINDOW_INTRO_UNAVAILABLEWAITING", 
    "WINDOW_ROSTERSLOTSETTINGS_BOTTOMRESULT", 
    "WINDOW_ROSTERSLOTSETTINGS_TABBTNLBL_RANGE", 
    "WINDOW_ROSTERSLOTSETTINGS_TABBTNLBL_VEHICLE", 
    "WINDOW_ROSTERSLOTSETTINGS_TITLE", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_CANCELBTN", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_HEADERTEXT", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_NATIONFIELDSET", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_SUBMITBTN", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_VEHICLELEVEL", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_VEHICLETYPE", 
    "WINDOW_STATICRALLYINFO_CANCELBTNLABEL", 
    "WINDOW_STATICRALLYINFO_JOINBTNLABEL", 
    "WINDOW_STATICRALLYINFO_JOININFO_ALREADYJOINED", 
    "WINDOW_STATICRALLYINFO_JOININFO_APPLICATIONCOOLDOWN", 
    "WINDOW_STATICRALLYINFO_JOININFO_INPROCESS", 
    "WINDOW_STATICRALLYINFO_JOININFO_INPROCESSOTHER", 
    "WINDOW_STATICRALLYINFO_JOININFO_JOIN", 
    "WINDOW_STATICRALLYINFO_LADDERINFO", 
    "WINDOW_STATICRALLYINFO_NOAWARDS", 
    "WINDOW_STATICRALLYINFO_NORALLYSELECTED", 
    "WINDOW_STATICRALLYINFO_STATICRALLY_STATSWINSPERCENT", 
    "WINDOW_STATICRALLYINFO_STATSBATTLESCOUNT", 
    "WINDOW_TITLE", 
    "WINDOW_UNITLISTVIEW_CREATE_BTN", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_COMMON", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_LEGIONARY", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_MEMBER", 
    "WINDOW_UNITLISTVIEW_ENTERTEXT_LEGIONARY", 
    "WINDOW_UNITLISTVIEW_ENTERTEXT_MEMBER", 
    "WINDOW_UNITLISTVIEW_FOUNDTEAMSDESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOITEMS", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_BTN", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_DESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_HEADER", 
    "WINDOW_UNITLISTVIEW_NOTEAMS_DESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOTEAMS_HEADER", 
    "WINDOW_UNITLISTVIEW_NOUNITSELECTED", 
    "WINDOW_UNITLISTVIEW_REFRESHLIST", 
    "WINDOW_UNITLISTVIEW_RENDERER_NEXT", 
    "WINDOW_UNITLISTVIEW_RENDERER_PREVIOUS", 
    "WINDOW_UNITLISTVIEW_RENDERER_REQUIREDVEHICLES", 
    "WINDOW_UNITLISTVIEW_RENDERER_SHOWMORE", 
    "WINDOW_UNITLISTVIEW_SELECTEDTEAM", 
    "WINDOW_UNITLISTVIEW_SORT_LABEL", 
    "WINDOW_UNITLISTVIEW_TEAM", 
    "WINDOW_UNITLISTVIEW_TEAMDESCRIPTION", 
    "WINDOW_UNITLISTVIEW_TITLE", 
    "WINDOW_UNITLISTVIEW_VEHICLES", 
    "WINDOW_UNIT_APPLYSLOTSSETTINGS", 
    "WINDOW_UNIT_AUTORECRUIT", 
    "WINDOW_UNIT_CANCELSLOTSETTINGS", 
    "WINDOW_UNIT_CANDIDATES", 
    "WINDOW_UNIT_CANDIDATES_LEGIONARIES", 
    "WINDOW_UNIT_CANDIDATES_TEAM", 
    "WINDOW_UNIT_CHAT", 
    "WINDOW_UNIT_CLOSEROOM", 
    "WINDOW_UNIT_DESCRIPTION", 
    "WINDOW_UNIT_DESCRIPTIONDEFAULT", 
    "WINDOW_UNIT_FIGHT", 
    "WINDOW_UNIT_INVITEFRIEND", 
    "WINDOW_UNIT_LEAVE", 
    "WINDOW_UNIT_LOCKSLOT", 
    "WINDOW_UNIT_MESSAGE_CANDIDATE", 
    "WINDOW_UNIT_MESSAGE_CURFEW", 
    "WINDOW_UNIT_MESSAGE_FALLOUTGROUPNOTREADY", 
    "WINDOW_UNIT_MESSAGE_FALLOUTLEVEL", 
    "WINDOW_UNIT_MESSAGE_FALLOUTMIN_LEVELRANGE", 
    "WINDOW_UNIT_MESSAGE_FALLOUTMIN_REQUIREDLEVEL", 
    "WINDOW_UNIT_MESSAGE_FORTIFICATIONNOTAVAILABLE", 
    "WINDOW_UNIT_MESSAGE_GETNOTREADY", 
    "WINDOW_UNIT_MESSAGE_GETREADY", 
    "WINDOW_UNIT_MESSAGE_HAS_FROZEN_VEHICLES", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERY", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERYBATTLE", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERYSORTIE", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_6", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_6_7", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_7", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_ENUM", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_UNRESOLVED", 
    "WINDOW_UNIT_MESSAGE_IN_PLAYERS_MATCHING", 
    "WINDOW_UNIT_MESSAGE_LEVEL", 
    "WINDOW_UNIT_MESSAGE_MAINTENANCE", 
    "WINDOW_UNIT_MESSAGE_MINSLOTS", 
    "WINDOW_UNIT_MESSAGE_PLAY_LIMITS_IS_ACTIVE", 
    "WINDOW_UNIT_MESSAGE_PREVIEWVEHICLEISPRESENT", 
    "WINDOW_UNIT_MESSAGE_READY", 
    "WINDOW_UNIT_MESSAGE_SQUADINBATTLE", 
    "WINDOW_UNIT_MESSAGE_TAKESLOTINROSTER", 
    "WINDOW_UNIT_MESSAGE_UNITISFULL", 
    "WINDOW_UNIT_MESSAGE_UNITISLOCKED", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_BROKEN", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_CREWNOTFULL", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_ISINBATTLE", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_NOTENOUGHVEHICLES", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_RENTISOVER", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_ROTATIONGROUPLOCKED", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_WRONGMODE", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_WRONGUNITDATA", 
    "WINDOW_UNIT_MESSAGE_VEHICLENOTSELECTED", 
    "WINDOW_UNIT_MESSAGE_VEHICLENOTVALID", 
    "WINDOW_UNIT_MESSAGE_VEHICLENOTVALIDFOREVENT", 
    "WINDOW_UNIT_MESSAGE_WAITCOMMANDER", 
    "WINDOW_UNIT_MESSAGE_WAITING", 
    "WINDOW_UNIT_NOTREADY", 
    "WINDOW_UNIT_OPENROOM", 
    "WINDOW_UNIT_RANGEVALUE", 
    "WINDOW_UNIT_READY", 
    "WINDOW_UNIT_ROSTERSETTINGSVIEW_OR", 
    "WINDOW_UNIT_SLOTHEADERTEXT", 
    "WINDOW_UNIT_SLOTSECONDTEXT", 
    "WINDOW_UNIT_SLOT_BATTLEROYALE", 
    "WINDOW_UNIT_SLOT_EMPTYSLOT", 
    "WINDOW_UNIT_SLOT_FREEZED", 
    "WINDOW_UNIT_SLOT_LOCKED", 
    "WINDOW_UNIT_SLOT_NOTALLOWED", 
    "WINDOW_UNIT_SLOT_NOTAVAILABLE", 
    "WINDOW_UNIT_SLOT_REQUIRED", 
    "WINDOW_UNIT_SLOT_TAKEPLACE", 
    "WINDOW_UNIT_TEAM", 
    "WINDOW_UNIT_TEAMMEMBERS", 
    "WINDOW_UNIT_TEAMPOINTS", 
    "WINDOW_UNIT_TEAMVEHICLES", 
    "WINDOW_UNIT_TEAMVEHICLESLBL", 
    "WINDOW_UNIT_TEAMVEHICLESSTUB", 
    "WINDOW_UNIT_UNITLISTVIEW_CAPTAIN", 
    "WINDOW_UNIT_UNITLISTVIEW_CLUBNAME", 
    "WINDOW_UNIT_UNITLISTVIEW_COMMANDER", 
    "WINDOW_UNIT_UNITLISTVIEW_DESCRIPTION", 
    "WINDOW_UNIT_UNITLISTVIEW_PAGINATIONDOWN", 
    "WINDOW_UNIT_UNITLISTVIEW_PAGINATIONUP", 
    "WINDOW_UNIT_UNITLISTVIEW_PLAYERS", 
    "WINDOW_UNIT_UNITNAME", 
    "WINDOW_UNIT_UNLOCKSLOT", 
    "WINDOW_VEHICLESELECTOR_BUTTONS_CANCEL", 
    "WINDOW_VEHICLESELECTOR_BUTTONS_SELECT", 
    "WINDOW_VEHICLESELECTOR_FILTERS_ALL", 
    "WINDOW_VEHICLESELECTOR_FILTERS_ALLLEVELS", 
    "WINDOW_VEHICLESELECTOR_FILTERS_LEVEL", 
    "WINDOW_VEHICLESELECTOR_FILTERS_MATCHES", 
    "WINDOW_VEHICLESELECTOR_INFO_INTRO", 
    "WINDOW_VEHICLESELECTOR_INFO_RESPAWN", 
    "WINDOW_VEHICLESELECTOR_INFO_SEARCH", 
    "WINDOW_VEHICLESELECTOR_INFO_UNIT", 
    "WINDOW_VEHICLESELECTOR_TITLE", 
    "window_unit_message_invalidlevelerror"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT.window_unit_message_invalidlevelerror

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBER_SPORT_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AUTO_SEARCH_COMMANDS_STATE", 
    "AUTO_SEARCH_CONFIRMATION_STATE", 
    "AUTO_SEARCH_ENEMY_RESPAWN_STATE", 
    "AUTO_SEARCH_ENEMY_STATE", 
    "AUTO_SEARCH_ERROR_STATE", 
    "AUTO_SEARCH_WAITING_PLAYERS_STATE", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_NONSTATIC", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_STATIC_AS_LEGIONARY", 
    "CYBER_SPORT_DIALOG_PY", 
    "CYBER_SPORT_DIALOG_UI", 
    "CYBER_SPORT_WINDOW_PY", 
    "CYBER_SPORT_WINDOW_UI", 
    "FLASH_ALIASES", 
    "INTRO_VIEW_PY", 
    "INTRO_VIEW_UI", 
    "PYTHON_ALIASES", 
    "PYTHON_STATICS_ALIASES", 
    "RANGE_ROSTER_SETTINGS_VIEW", 
    "ROSTER_FLAGS", 
    "ROSTER_LEVELS", 
    "ROSTER_LEVEL_SEPARATOR", 
    "ROSTER_SEPARATOR", 
    "ROSTER_SLOT_SETTINGS_WINDOW_PY", 
    "ROSTER_SLOT_SETTINGS_WINDOW_UI", 
    "ROSTER_TYPES", 
    "UNITS_LIST_VIEW_PY", 
    "UNITS_LIST_VIEW_UI", 
    "UNIT_VIEW_PY", 
    "UNIT_VIEW_UI", 
    "VEHICLE_SELECTOR_POPUP_PY", 
    "VEHICLE_SELECTOR_POPUP_UI", 
    "VEHICLE_SELECTOR_VIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChangeCommentUnitCtx__comment", 
    "getComment", 
    "getRequestType", 
    "isCommentChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.isCommentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChangeOpenedUnitCtx__isOpened", 
    "getRequestType", 
    "isOpened"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_CloseSlotUnitCtx__isClosed", 
    "_CloseSlotUnitCtx__slotIdx", 
    "getRequestType", 
    "getSlotIdx", 
    "isClosed"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.isClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_KickPlayerUnitCtx__databaseID", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LockUnitCtx__isLocked", 
    "getRequestType", 
    "isLocked"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.MESSENGER_VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCriteria"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx.getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SetRostersSlotsUnitCtx__items", 
    "addRosterSlot", 
    "getRequestType", 
    "getRosterSlots"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.addRosterSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosterSlotIdx, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.getRosterSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SetVehicleUnitCtx__vehInvID", 
    "_SetVehicleUnitCtx__vehTypeCD", 
    "getRequestType", 
    "getVehInvID", 
    "getVehTypeCD", 
    "setReady"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getVehInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getVehTypeCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.UNIT_SLOT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ANY", 
    "REMOVE"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.iterVehTypeCDsInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestVehTypeCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.LockUnitCtx.isLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.leaveSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.editDescriptionRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setCommentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_updateRallyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setActionButtonStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.assignSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.showFAQWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.onSlotsHighlihgtingNeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberVehicleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMemberOfflineS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_getCandidatesDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.inviteFriendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setVehiclesTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.toggleReadyStateRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_highlightSlotsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.as_setMembersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomViewMeta.ignoreUserRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.isClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CloseSlotUnitCtx.getSlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeOpenedUnitCtx.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.MESSENGER_VIEW_ALIAS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.KickPlayerUnitCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.isCommentChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.ChangeCommentUnitCtx.getComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getVehInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetVehicleUnitCtx.getVehTypeCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.rally.vo_converters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.RosterSlotCtx.getCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.isRemove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.AssignUnitCtx.getSlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **INHERITS** -> gui.Scaleform.daapi.view.meta.BaseRallyRoomViewMeta.BaseRallyRoomViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.leaveSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._destroyRelatedView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateVehiclesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__onVehicleSelectHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__handleCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.assignSlotRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.chooseVehicleRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onSlotsHighlihgtingNeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.toggleReadyStateRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToAssign (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitRejoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.rebuildCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitErrorReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onUsersReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._selectVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToChangeComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToCloseSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerInSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateMembersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.initCandidatesDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerVehDictChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.isPlayerInUnit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._setActionButtonState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.getAvailableSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__setMemberStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.showFAQWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayerBecomeCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._getVehicleSelectorDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.editDescriptionRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.getCoolDownRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitPlayersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToUpdateRoster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._BaseRallyRoomView__getRosterSlotCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._closeSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.onUnitCurfewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._updateRallyData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.inviteFriendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.ignoreUserRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToKickUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView._getVehicleSelectorVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.BaseRallyRoomView.requestToUnassign (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBERSPORT.window_unit_message_invalidlevelerror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.CYBER_SPORT_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.getRosterSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView.SetRostersSlotsUnitCtx.addRosterSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.BaseRallyRoomView - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)