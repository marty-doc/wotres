# gui.prb_control.items.unit_seqs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.items.unit_seqs
- **Objects:** 52
- **Updated:** 2026-12-02 11:15:47

## Objects

### gui.prb_control.items.unit_seqs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/items/unit_seqs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CREATOR_ROSTER_SLOT_INDEXES", 
    "PlayerUnitInfo", 
    "UnitFlags", 
    "UnitsListItem", 
    "UnitsListIterator", 
    "UnitsUpdateIterator", 
    "passCensor"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "accID", 
    "accountWTR", 
    "badges", 
    "canAssignToSlot", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "extraData", 
    "getAvailableSlots", 
    "getBadge", 
    "getExtraData", 
    "getFullName", 
    "getRegion", 
    "getSlotsToVehicles", 
    "getTimeJoin", 
    "getVehiclesCDs", 
    "getVehiclesToSlot", 
    "getVehiclesToSlots", 
    "hasPremium", 
    "igrType", 
    "isCommander", 
    "isCurrentPlayer", 
    "isFinishAssembling", 
    "isInArena", 
    "isInQueue", 
    "isInSearch", 
    "isInSlot", 
    "isInvite", 
    "isLegionary", 
    "isOffline", 
    "isReady", 
    "itemsCache", 
    "lobbyContext", 
    "name", 
    "rating", 
    "regionCode", 
    "role", 
    "slotIdx", 
    "timeJoin", 
    "unit", 
    "unitMgrID", 
    "vehDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getAvailableSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getRegion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getSlotsToVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getTimeJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesToSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isFinishAssembling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isLegionary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.PlayerUnitInfo.isOffline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_UnitFlags__flags", 
    "_UnitFlags__flagsDiff", 
    "_UnitFlags__isReady", 
    "isArenaFinished", 
    "isArenaFinishedChanged", 
    "isChanged", 
    "isDevMode", 
    "isExternalLegionariesMatchingChanged", 
    "isExternalLocked", 
    "isExternalLockedStateChanged", 
    "isFinishAssembling", 
    "isFinishAssemblingStateChanged", 
    "isFreezed", 
    "isInArena", 
    "isInArenaChanged", 
    "isInExternalLegionariesMatching", 
    "isInIdle", 
    "isInQueue", 
    "isInQueueChanged", 
    "isInSearch", 
    "isLocked", 
    "isLockedStateChanged", 
    "isOnlyRosterWaitChanged", 
    "isOpened", 
    "isOpenedStateChanged", 
    "isReady", 
    "isSearchStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isArenaFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isArenaFinishedChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isDevMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isExternalLegionariesMatchingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isExternalLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isExternalLockedStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isFinishAssembling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isFinishAssemblingStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isFreezed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isInArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isInArenaChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isInExternalLegionariesMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isInIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.unit_seqs.UnitFlags.isInQueueChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.unit_seqs.UnitFlags.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isLockedStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isOnlyRosterWaitChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.unit_seqs.UnitFlags.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isOpenedStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitFlags.isSearchStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitFlags"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitsListItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "cfdUnitID", 
    "commandSize", 
    "creator", 
    "description", 
    "extra", 
    "flags", 
    "isRosterSet", 
    "peripheryID", 
    "playersCount", 
    "rating", 
    "unitMgrID", 
    "update", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitsListItem.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.unit_seqs.UnitsListItem"
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitsListIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requester, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.UnitsUpdateIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requester, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.items.unit_seqs.passCensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.items.unit_seqs.UnitsListItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_seqs.UnitsListItem - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitsListItem.update (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isOpened (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isArenaFinished (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isExternalLockedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isLockedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isExternalLegionariesMatchingChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isReady (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isFreezed (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isInExternalLegionariesMatching (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isDevMode (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isArenaFinishedChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isInArena (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isFinishAssemblingStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isInQueue (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isInArenaChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isOpenedStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isInSearch (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isInQueueChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isInIdle (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isExternalLocked (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isSearchStateChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isOnlyRosterWaitChanged (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.UnitFlags - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.UnitFlags.isLocked (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.getSlotsToVehicles (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesCDs (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.getTimeJoin (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.getAvailableSlots (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInvite (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesToSlots (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInQueue (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInSearch (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.getExtraData (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.isCommander (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.getRegion (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.isLegionary (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.isInArena (Runtime class dictionary)
- gui.prb_control.items.unit_seqs.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.unit_seqs.PlayerUnitInfo.getVehiclesToSlot (Runtime class dictionary)