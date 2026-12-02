# ClientUnitMgr

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/ClientUnitMgr
- **Objects:** 140
- **Updated:** 2026-12-02 10:56:46

## Objects

### ClientUnitMgr

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/ClientUnitMgr.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CMD_NAMES", 
    "ClientUnit", 
    "ClientUnitBrowser", 
    "ClientUnitMgr", 
    "Event", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "UNIT_BROWSER_CMD", 
    "UNIT_BROWSER_TYPE", 
    "UNIT_ERROR", 
    "UNIT_SLOT", 
    "UnitClientAPI", 
    "UnitRosterSlot", 
    "absolute_import", 
    "iteritems", 
    "listvalues", 
    "pickle"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "_addPlayer", 
    "_changePlayerRole", 
    "_clearVehicle", 
    "_closeSlot", 
    "_delProfileVehicle", 
    "_giveLeadership", 
    "_openSlot", 
    "_removePlayer", 
    "_setEstimatedTimeInQueue", 
    "_setProfileVehicle", 
    "_setReadyMask", 
    "_setUnitFlags", 
    "_setVehicle", 
    "_setVehicleList", 
    "_unpackPlayer", 
    "_unpackVehicleDict", 
    "arePlayersReady", 
    "clearAutoSearchFlags", 
    "destroy", 
    "getComment", 
    "getCreator", 
    "getCreatorDBID", 
    "getEstimatedTimeInQueue", 
    "getExtra", 
    "getFlags", 
    "getFreeSlots", 
    "getLegionarySlots", 
    "getMemberVehicles", 
    "getMembers", 
    "getModalTimestamp", 
    "getPlayer", 
    "getPlayerSlotIdx", 
    "getPlayerSlots", 
    "getPlayers", 
    "getPrebattleType", 
    "getProfiles", 
    "getReadyMask", 
    "getRoster", 
    "getRosterTypeID", 
    "getSelectedVehicleLevels", 
    "getVehicles", 
    "isEvent", 
    "isOccupied", 
    "isPlayerReadyInSlot", 
    "isPrebattlesSquad", 
    "isRosterSet", 
    "isSlotClosed", 
    "isSlotDisabled", 
    "isSlotFree", 
    "isSquad", 
    "lock", 
    "removeAutoSearchFlags", 
    "setAutoSearchFlags", 
    "setComment", 
    "setModalTimestamp", 
    "unlock", 
    "unpackOps", 
    "updateUnitExtras"
  ], 
  "bases": [
    "UnitBase.UnitBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit._addPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit._changePlayerRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, roleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit._clearVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.ClientUnit._closeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit._delProfileVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.ClientUnit._giveLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newLeaderDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit._openSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit._removePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit._setEstimatedTimeInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, estimatedTimeInQueue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### ClientUnitMgr.ClientUnit._setProfileVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, vehCompDescr, vehOutfitCD, seasonType, marksOnGun, prestigeLevel, stFrags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.ClientUnit._setReadyMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit._setUnitFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit._setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, vehTypeCompDescr, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.ClientUnit._setVehicleList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, vehShortList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.ClientUnit._unpackPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedOps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit._unpackVehicleDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedOps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.ClientUnit.arePlayersReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### ClientUnitMgr.ClientUnit.clearAutoSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### ClientUnitMgr.ClientUnit.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getCreatorDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getEstimatedTimeInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### ClientUnitMgr.ClientUnit.getExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### ClientUnitMgr.ClientUnit.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getFreeSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getLegionarySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getMemberVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.ClientUnit.getMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getModalTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getPlayerSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getPlayerSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientUnitMgr.ClientUnit.getProfiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getReadyMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.getRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### ClientUnitMgr.ClientUnit.getRosterTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### ClientUnitMgr.ClientUnit.getSelectedVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.ClientUnit.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.ClientUnit.isEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### ClientUnitMgr.ClientUnit.isOccupied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.isPlayerReadyInSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.isPrebattlesSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientUnitMgr.ClientUnit.isRosterSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### ClientUnitMgr.ClientUnit.isSlotClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.isSlotDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.isSlotFree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.isSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.removeAutoSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.setAutoSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.setComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strComment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.setModalTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverTimestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.unpackOps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnit.updateUnitExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnit"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### ClientUnitMgr.ClientUnitBrowser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "clear", 
    "left", 
    "onError", 
    "onResultsSet", 
    "onResultsUpdate", 
    "recenter", 
    "refresh", 
    "right", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitBrowser.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitBrowser.left

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitBrowser.onError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitBrowser.onResultsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pickledBrowserResultsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitBrowser.onResultsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pickledBrowserUpdatesDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitBrowser.recenter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitBrowser.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitBrowser.right

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitBrowser.subscribe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### ClientUnitMgr.ClientUnitBrowser.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitBrowser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### ClientUnitMgr.ClientUnitMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ClientUnitMgr__getNextRequestID", 
    "_callAPI", 
    "_clearUnit", 
    "_doUnitCmd", 
    "_restore", 
    "clear", 
    "doCustomUnitCmd", 
    "invite", 
    "join", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "setAllRosterSlots", 
    "unit"
  ], 
  "bases": [
    "AccountUnitAPI.UnitClientAPI"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitMgr._ClientUnitMgr__getNextRequestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### ClientUnitMgr.ClientUnitMgr._callAPI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitMgr._clearUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitMgr._doUnitCmd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitMgr._restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### ClientUnitMgr.ClientUnitMgr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitMgr.doCustomUnitCmd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitMgr.invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientUnitMgr.ClientUnitMgr.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitMgr.onUnitCallOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitMgr.onUnitError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, unitMgrID, errorCode, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitMgr.onUnitNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### ClientUnitMgr.ClientUnitMgr.onUnitUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgrID, packedUnit, packedOps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.ClientUnitMgr.setAllRosterSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosterDefsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### ClientUnitMgr.ClientUnitMgr.unit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientUnitMgr.ClientUnitMgr"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ClientUnitMgr.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ClientUnitMgr.UNIT_BROWSER_CMD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LEFT", 
    "REFRESH", 
    "RIGHT"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UNIT_BROWSER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "NOT_RATED_UNITS"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UNIT_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 116, 
  "attribute_names": [
    "ACCOUNT_BANNED", 
    "ACCOUNT_RESTORED", 
    "ADD_MEMBER_FAIL", 
    "ADD_PLAYER_FAIL", 
    "ALREADY_INVITED", 
    "ALREADY_IN_SLOT", 
    "ALREADY_JOINED_UNIT", 
    "ASSIGN_MEMBER_FAIL", 
    "ASYNC_CALL_FAILED", 
    "BAD_ACCOUNT_TYPE", 
    "BAD_ARENA_BONUS_TYPE", 
    "BAD_CLAN", 
    "BAD_DIVISION", 
    "BAD_FALLOUT_TYPE", 
    "BAD_JOINING_ACC", 
    "BAD_PARAMS", 
    "BAD_POINTS_SUM", 
    "BAD_ROSTER_PACK", 
    "BAD_SLOT_IDX", 
    "BAD_VEHICLES_SET", 
    "BAD_VEHICLE_LEVEL", 
    "BAD_VEHICLE_TYPE", 
    "BAD_WGSH_CMD", 
    "CANNOT_LEAD", 
    "CANT_CHANGE_DIVISION", 
    "CANT_FIND_UNIT_MGR", 
    "CANT_INVITE", 
    "CANT_PICK_LEADER", 
    "CLAN_CHANGED", 
    "COMP7_QUALIFICATION", 
    "COOLDOWN", 
    "EXPIRED_PLAY_LIMITS", 
    "EXPIRED_PLAY_LIMITS_TO_COMMANDER", 
    "EXTERNAL_UNIT_NOT_ENABLED", 
    "FAIL_EXT_ACCOUNT_CALL", 
    "FAIL_EXT_BATTLE_MGR_CALL", 
    "FAIL_EXT_UNIT_MGR_CALL", 
    "FAIL_EXT_UNIT_QUEUE_CALL", 
    "FAIL_EXT_UNIT_QUEUE_START", 
    "FAIL_UNIT_METHOD", 
    "FORT_BATTLE_END", 
    "GET_READY_VEHICLE_FAIL", 
    "GET_VEHICLE_FAIL", 
    "HAS_IN_ARENA_MEMBERS", 
    "INSUFFICIENT_ROLE", 
    "INVALID_ACCOUNT", 
    "INVITE_REMOVED", 
    "JOIN_CTX_LOCK", 
    "KICKED_CANDIDATE", 
    "KICKED_PLAYER", 
    "KICKED_PLAYER_TO_JOIN_ASSEMBLED_UNIT", 
    "KICKED_SEARCH_ONLY_PLAYER", 
    "LEGIONARIES_FORBIDDEN", 
    "MODE_OFFLINE", 
    "NOT_IDLE", 
    "NOT_INVITED", 
    "NOT_IN_QUEUE", 
    "NOT_IN_SEARCH", 
    "NOT_READY", 
    "NO_ACCOUNT", 
    "NO_ARENA_VEHICLES", 
    "NO_AVAILABLE_SLOTS", 
    "NO_CLAN_MEMBERS", 
    "NO_PLAYER", 
    "NO_UNIT", 
    "NO_UNIT_ASSEMBLER", 
    "NO_UNIT_MGR", 
    "NO_VEHICLES", 
    "OFFLINE_PLAYER", 
    "OFF_SEASON", 
    "OK", 
    "PLAYER_IGNORED", 
    "PLAYER_READY", 
    "PREV_RATED_BATTLE_IN_PROGRESS", 
    "REMOVED_PLAYER", 
    "REMOVE_PLAYER_FAIL", 
    "RESTRICT_INVITED", 
    "RESTRICT_LEGIONARIES", 
    "SET_MEMBER_READY_FAIL", 
    "SLOT_NOT_CLOSED", 
    "SLOT_OCCUPIED", 
    "SLOT_RESERVED", 
    "SORTIES_FORBIDDEN", 
    "SPEC_BATTLE_END", 
    "TIMEOUT", 
    "TOO_FEW_POINTS", 
    "TOO_FEW_VEHICLES", 
    "TOO_FEW_VEHICLE_TYPE", 
    "TOO_MANY_CLOSED_SLOTS", 
    "TOO_MANY_LEGIONARIES", 
    "TOO_MANY_ROSTERS", 
    "TOO_MANY_VEHICLES", 
    "TOO_MANY_VEHICLE_TYPE", 
    "UNIT_ADD_FAIL", 
    "UNIT_ASSEMBLER_DISABLED", 
    "UNIT_ASSEMBLER_NO_DATE_RECEIVED", 
    "UNIT_ASSEMBLER_NO_MATCH_POSSIBLE", 
    "UNIT_ASSEMBLER_TIMEOUT", 
    "UNIT_ASSEMBLER_UNIT_NOT_SUPPORTED", 
    "UNIT_BACK_TO_QUEUE", 
    "UNIT_CHANGED_LEADER", 
    "UNIT_DESTROYED", 
    "UNIT_KICKED_FROM_QUEUE", 
    "UNIT_LOCKED_IN_QUEUE", 
    "UNIT_MGR_ENTITY_CREATION_FAIL", 
    "UNIT_NOT_IN_QUEUE", 
    "UNIT_RESTORED", 
    "VEHICLE_MISMATCH", 
    "VEHICLE_NOT_CHOSEN", 
    "WAITING_FOR_JOIN", 
    "WRONG_UNITMGR", 
    "WRONG_UNIT_API", 
    "WRONG_UNIT_REQUISITES", 
    "WRONG_VEHICLE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UNIT_SLOT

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

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_callAPI", 
    "_callUnitAPI", 
    "_doCreate", 
    "_doUnitCmd", 
    "assign", 
    "closeSlot", 
    "create", 
    "createBattleRoyaleSquad", 
    "createEpicSquad", 
    "createEventSquad", 
    "createFunRandomSquad", 
    "createMapboxSquad", 
    "createSquad", 
    "createSquadByPrbType", 
    "createSquadByQueueType", 
    "doUnitCmd", 
    "fit", 
    "getUnitMgrID", 
    "giveLeadership", 
    "invite", 
    "join", 
    "kick", 
    "leave", 
    "lockUnit", 
    "openUnit", 
    "reassign", 
    "setAllRosterSlots", 
    "setArenaType", 
    "setComment", 
    "setDevMode", 
    "setGameplaysMask", 
    "setMember", 
    "setReady", 
    "setRosterSlot", 
    "setVehicle", 
    "setVehicleList", 
    "setVehicleType", 
    "startAutoSearch", 
    "startBattle", 
    "stopAutoSearch", 
    "stopBattle", 
    "unassign", 
    "unfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI._callAPI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI._callUnitAPI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI._doCreate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI._doUnitCmd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.assign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.closeSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.createBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.createEpicSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.createEventSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### ClientUnitMgr.UnitClientAPI.createFunRandomSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.createMapboxSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.createSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.createSquadByPrbType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.createSquadByQueueType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### ClientUnitMgr.UnitClientAPI.doUnitCmd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.fit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.getUnitMgrID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.giveLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.invite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite, comment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ClientUnitMgr.UnitClientAPI.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.kick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.lockUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.openUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.reassign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.setAllRosterSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### ClientUnitMgr.UnitClientAPI.setArenaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.setComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strComment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.setDevMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.setGameplaysMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameplaysMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.setMember

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.setReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.setRosterSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### ClientUnitMgr.UnitClientAPI.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.UnitClientAPI.setVehicleList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.UnitClientAPI.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ClientUnitMgr.UnitClientAPI.startAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userFilterFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.startBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.stopAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.stopBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.unassign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitClientAPI.unfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientUnitMgr.UnitClientAPI"
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.UnitRosterSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_LEVELS"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRosterSlot"
  ]
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### ClientUnitMgr.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ClientUnitMgr.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- ClientUnitMgr.UnitClientAPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.stopAutoSearch (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setAllRosterSlots (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.createFunRandomSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.unfit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.unassign (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setVehicle (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.assign (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setMember (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.createSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.fit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.closeSlot (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setRosterSlot (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setDevMode (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.createEpicSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.createEventSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.createMapboxSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.startBattle (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.openUnit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.kick (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.lockUnit (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setGameplaysMask (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.invite (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setVehicleType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI._callAPI (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.doUnitCmd (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.createSquadByPrbType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.createSquadByQueueType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI._doUnitCmd (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.startAutoSearch (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setVehicleList (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.createBattleRoyaleSquad (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.giveLeadership (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI._doCreate (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.join (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setComment (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI._callUnitAPI (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.leave (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setArenaType (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.setReady (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.reassign (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.getUnitMgrID (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.stopBattle (Runtime class dictionary)
- ClientUnitMgr.UnitClientAPI - **DECLARES_METHOD** -> ClientUnitMgr.UnitClientAPI.create (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientUnitMgr.ClientUnitBrowser - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitBrowser.right (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitBrowser.onResultsSet (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitBrowser.onError (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitBrowser.clear (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitBrowser.refresh (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitBrowser.recenter (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitBrowser.subscribe (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitBrowser.unsubscribe (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitBrowser.left (Runtime class dictionary)
- ClientUnitMgr.ClientUnitBrowser - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitBrowser.onResultsUpdate (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **INHERITS** -> UnitBase.UnitBase (Runtime class __bases__)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getPlayerSlotIdx (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._setReadyMask (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._setEstimatedTimeInQueue (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getReadyMask (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getEstimatedTimeInQueue (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._closeSlot (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getProfiles (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.unlock (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getMembers (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._setVehicleList (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.isSlotFree (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.arePlayersReady (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._unpackVehicleDict (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.isSlotClosed (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._addPlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getLegionarySlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._unpackPlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getRoster (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._setProfileVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._setVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.removeAutoSearchFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getVehicles (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getCreatorDBID (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getMemberVehicles (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getPlayers (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._openSlot (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getCreator (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.isOccupied (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.clearAutoSearchFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.destroy (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._setUnitFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getSelectedVehicleLevels (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getExtra (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.isEvent (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getPlayerSlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getFreeSlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._clearVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getPrebattleType (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.isPrebattlesSquad (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.isRosterSet (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getComment (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._giveLeadership (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._removePlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.lock (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.unpackOps (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.updateUnitExtras (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.isPlayerReadyInSlot (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._changePlayerRole (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.isSquad (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.isSlotDisabled (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.setComment (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getRosterTypeID (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getModalTimestamp (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getPlayer (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.setAutoSearchFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.setModalTimestamp (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit.getFlags (Runtime class dictionary)
- ClientUnitMgr.ClientUnit - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnit._delProfileVehicle (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **INHERITS** -> AccountUnitAPI.UnitClientAPI (Runtime class __bases__)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr._ClientUnitMgr__getNextRequestID (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr.onUnitCallOk (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr.invite (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr.setAllRosterSlots (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr.doCustomUnitCmd (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr._doUnitCmd (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr._clearUnit (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr.onUnitNotify (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr.onUnitUpdate (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_PROPERTY** -> ClientUnitMgr.ClientUnitMgr.unit (Runtime property descriptor)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr._callAPI (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr.join (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr.clear (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr._restore (Runtime class dictionary)
- ClientUnitMgr.ClientUnitMgr - **DECLARES_METHOD** -> ClientUnitMgr.ClientUnitMgr.onUnitError (Runtime class dictionary)
- ClientUnitMgr - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- ClientUnitMgr - **IMPORTS** -> Event (Runtime module namespace reference)
- ClientUnitMgr.UnitRosterSlot - **INHERITS** -> UnitRoster.BaseUnitRosterSlot (Runtime class __bases__)