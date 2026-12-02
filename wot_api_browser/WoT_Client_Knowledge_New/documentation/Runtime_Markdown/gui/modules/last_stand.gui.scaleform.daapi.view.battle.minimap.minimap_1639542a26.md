# last_stand.gui.scaleform.daapi.view.battle.minimap.minimap

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.minimap.minimap
- **Objects:** 253
- **Updated:** 2026-12-02 11:21:21

## Objects

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "AreaMarkerEntry", 
    "AreaStaticMarkerPlugin", 
    "ArenaVehiclesPlugin", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_CTRL_ID", 
    "BaseAreaMarkerEntriesPlugin", 
    "BattleReplay", 
    "CenteredPersonalEntriesPlugin", 
    "ClassicTeleportPlugin", 
    "EquipmentsPlugin", 
    "GUI", 
    "INVALID_TARGET_ID", 
    "IS_DEVELOPMENT", 
    "LSAreaMarkerEntriesPlugin", 
    "LSAreaStaticMarkerPlugin", 
    "LSArenaPhasesComponent", 
    "LSEquipmentsPlugin", 
    "LSMarkerComponentNames", 
    "LSMinimapComponent", 
    "LSMinimapMeta", 
    "LSMinimapPingPlugin", 
    "LSMinimapScaleMixin", 
    "LSMinimapVehiclesPlugin", 
    "LSPersonalEntriesPlugin", 
    "LSTeleportPlugin", 
    "LS_ROLE_PREFIX", 
    "MINIMAP_SCALE_TYPES", 
    "MarkerType", 
    "Math", 
    "MinimapEntry", 
    "MinimapPingPlugin", 
    "ReplyState", 
    "SimplePlugin", 
    "StaticDeathZoneVisual", 
    "_BASE_PING_RANGE", 
    "_C_NAME", 
    "_LOCATION_PING_RANGE", 
    "absolute_import", 
    "avatar_getter", 
    "division", 
    "findFirst", 
    "findMarkerEntity", 
    "getVehicleRole", 
    "makeCallbackWeak", 
    "makeMousePositionToEpicWorldPosition", 
    "nextTick", 
    "settings", 
    "viewvalues"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getBCMarkerType", 
    "getIsReplied", 
    "getTargetID", 
    "hasAnimation", 
    "setHasAnimation", 
    "setIsReplied"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getBCMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getIsReplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.hasAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.setHasAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.setIsReplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AreaStaticMarkerPlugin__addStaticMarker", 
    "_AreaStaticMarkerPlugin__calculateMarkerScale", 
    "_AreaStaticMarkerPlugin__checkMarkers", 
    "_AreaStaticMarkerPlugin__delStaticMarker", 
    "_onReplyFeedbackReceived", 
    "applyNewSize", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__addStaticMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__calculateMarkerScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minimapSizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__checkMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__delStaticMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "_ArenaVehiclesPlugin__addEntryToPool", 
    "_ArenaVehiclesPlugin__aoiEstimateRadius", 
    "_ArenaVehiclesPlugin__aoiToFarCallbacksIDs", 
    "_ArenaVehiclesPlugin__canShowVehicleHp", 
    "_ArenaVehiclesPlugin__clearAoIToFarCallback", 
    "_ArenaVehiclesPlugin__clearDestroyCallback", 
    "_ArenaVehiclesPlugin__destroyCallbacksIDs", 
    "_ArenaVehiclesPlugin__destroyDuration", 
    "_ArenaVehiclesPlugin__flagHpMinimap", 
    "_ArenaVehiclesPlugin__flags", 
    "_ArenaVehiclesPlugin__getSpottedAnimation", 
    "_ArenaVehiclesPlugin__handleAoIToFarCallback", 
    "_ArenaVehiclesPlugin__handleDestroyCallback", 
    "_ArenaVehiclesPlugin__handleShowExtendedInfo", 
    "_ArenaVehiclesPlugin__isDestroyImmediately", 
    "_ArenaVehiclesPlugin__isObserver", 
    "_ArenaVehiclesPlugin__isSPG", 
    "_ArenaVehiclesPlugin__onMinimapVehicleAdded", 
    "_ArenaVehiclesPlugin__onMinimapVehicleRemoved", 
    "_ArenaVehiclesPlugin__onTeamChanged", 
    "_ArenaVehiclesPlugin__playSpottedSound", 
    "_ArenaVehiclesPlugin__playerVehicleID", 
    "_ArenaVehiclesPlugin__replayRegistrator", 
    "_ArenaVehiclesPlugin__setActive", 
    "_ArenaVehiclesPlugin__setAlive", 
    "_ArenaVehiclesPlugin__setAoIToFarCallback", 
    "_ArenaVehiclesPlugin__setDestroyCallback", 
    "_ArenaVehiclesPlugin__setDestroyed", 
    "_ArenaVehiclesPlugin__setGUILabel", 
    "_ArenaVehiclesPlugin__setLocationAndMatrix", 
    "_ArenaVehiclesPlugin__showDestroyEntries", 
    "_ArenaVehiclesPlugin__showFeatures", 
    "_ArenaVehiclesPlugin__showMinimapHP", 
    "_ArenaVehiclesPlugin__showVehicleHp", 
    "_ArenaVehiclesPlugin__switchToVehicle", 
    "_ArenaVehiclesPlugin__tempHealthStorage", 
    "_convertSettingToFeatures", 
    "_getDisplayedName", 
    "_getDisplayedVehicleClassTag", 
    "_getGuiPropsName", 
    "_getIsObserver", 
    "_getPlayerVehicleID", 
    "_getSymbolName", 
    "_hideVehicle", 
    "_notifyVehicleAdded", 
    "_notifyVehicleRemoved", 
    "_onMinimapFeedbackReceived", 
    "_onVehicleFeedbackReceived", 
    "_onVehicleHealthChanged", 
    "_setInAoI", 
    "_setVehicleInfo", 
    "_showVehicle", 
    "_skipMarker", 
    "addVehicleInfo", 
    "getVehiclePosition", 
    "invalidateArenaInfo", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "setSettings", 
    "setShowMinimapHP", 
    "start", 
    "stop", 
    "updateControlMode", 
    "updatePositions", 
    "updateSettings", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin", 
    "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController"
  ]
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, isSpotted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, guiLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showHp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevCtrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._convertSettingToFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, previous, settingsType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getDisplayedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getGuiPropsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getPlayerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Vehicles

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getSymbolName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._hideVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._notifyVehicleAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, entityID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, currH, maxH)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._setInAoI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, isInAoI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Vehicles

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._showVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, location)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._skipMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Vehicles

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.getVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.setShowMinimapHP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updatePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BATTLE_CHAT_COMMAND_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "createMarker", 
    "deleteMarker", 
    "invoke", 
    "setActive", 
    "setMatrix", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, symbol, container, matrix, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CenteredPersonalEntriesPlugin__centerMapBasedOnMode", 
    "_CenteredPersonalEntriesPlugin__mode", 
    "_CenteredPersonalEntriesPlugin__savedEntry", 
    "_getPostmortemCenterEntry", 
    "initControlMode", 
    "updateControlMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin._CenteredPersonalEntriesPlugin__centerMapBasedOnMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin._getPostmortemCenterEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin.initControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onMinimapClicked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EquipmentsPlugin__generator", 
    "_EquipmentsPlugin__onEquipmentMarkerShown", 
    "_getSymbolFromMarker", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin._EquipmentsPlugin__onEquipmentMarkerShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin._getSymbolFromMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.INVALID_TARGET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_LSAreaMarkerEntriesPlugin__checkReplayFeedback", 
    "_LSAreaMarkerEntriesPlugin__onReplyFeedbackReceived", 
    "_addEntryEx", 
    "_getMarkerFromTargetID", 
    "createMarker", 
    "setEntryParameters", 
    "setHasAnimation", 
    "start", 
    "stop"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._LSAreaMarkerEntriesPlugin__checkReplayFeedback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._LSAreaMarkerEntriesPlugin__onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._addEntryEx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._getMarkerFromTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.createMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.setEntryParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.setHasAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_addEntry"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.AreaStaticMarkerPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin._addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LS_EQ_MARKER_TO_SYMBOL", 
    "_SYMBOL_DEATH_ZONE", 
    "_getSymbolFromMarker"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.EquipmentsPlugin"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin._getSymbolFromMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMarkerComponentNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_DEFAULT_ARENA_SIZE", 
    "_MINIMAP_1M_IN_PX", 
    "_SZ_MARGIN", 
    "_createFlashComponent", 
    "_dispose", 
    "_getSafeZoneScale", 
    "_onShowDeathZone", 
    "_populate", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "changeMinimapZoom", 
    "getVisualBounds", 
    "setEntryParameters", 
    "setMinimapCenterEntry"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._createFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._getSafeZoneScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dzVisual)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._onShowDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dzVisual)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._processMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minSize, maxSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.changeMinimapZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.getVisualBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.setEntryParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.setMinimapCenterEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setMapDimensionsS", 
    "as_setZoomModeS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta.as_setMapDimensionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, widthPx, heightPx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta.as_setZoomModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getClickPosition", 
    "_getIdByBaseNumber", 
    "_getNearestMarkerEntity", 
    "_make3DPingEntity", 
    "_processCommandByPosition"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getClickPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getIdByBaseNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getNearestMarkerEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inPosition, pingRange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._make3DPingEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._processCommandByPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, locationCommand, position, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "REAL_SCALE_CONTAINERS", 
    "_addEntry"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin._addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getDisplayedVehicleClassTag", 
    "_onHideVehicleOnMinimap", 
    "lsBattleGuiCtrl", 
    "start", 
    "stop"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin._getDisplayedVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin._onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SYMBOL", 
    "_onShowDeathZone", 
    "_setMinimapCenter", 
    "initControlMode", 
    "start", 
    "stop", 
    "updateControlMode"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
    "gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin._onShowDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dzVisual)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin._setMinimapCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.initControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getClickPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicTeleportPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin._getClickPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LS_ROLE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MINIMAP_SCALE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ADAPTED_SCALE", 
    "NATIVE", 
    "NO_SCALE", 
    "PROPORTIONAL", 
    "REAL_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_entryID", 
    "_isActive", 
    "_matrix", 
    "clear", 
    "getID", 
    "getMatrix", 
    "isActive", 
    "setActive", 
    "setMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.getMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_MinimapPingPlugin__handleKeyDownEvent", 
    "_MinimapPingPlugin__handleKeyUpEvent", 
    "_MinimapPingPlugin__haveHintsLeft", 
    "_getClickPosition", 
    "_getIdByBaseNumber", 
    "_getNearestLocationIDForPosition", 
    "_make3DGoingToPing", 
    "_make3DPingBases", 
    "_make3DSPGAimArea", 
    "_processCommandByPosition", 
    "_processReplyCommand", 
    "_replyPing3DMarker", 
    "_setupKeyBindingEvents", 
    "_specialMinimapCommand", 
    "getHintSection", 
    "onMinimapClicked", 
    "sessionProvider", 
    "start", 
    "stop", 
    "updateControlMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.SimpleMinimapPingPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__handleKeyDownEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__handleKeyUpEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__haveHintsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getClickPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getIdByBaseNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getNearestLocationIDForPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (position, pRange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DGoingToPing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, mapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DPingBases

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DSPGAimArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, mapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._processCommandByPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, locationCommand, position, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._processReplyCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyState, commands, uniqueId, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._replyPing3DMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, uniqueId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._setupKeyBindingEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSPGAndStrategicView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._specialMinimapCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, mapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.getHintSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ReplyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CAN_CANCEL_REPLY", 
    "CAN_CONFIRM", 
    "CAN_REPLY", 
    "CAN_RESPOND", 
    "NO_REPLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ReplyState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ReplyState"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_addEntry", 
    "_arenaDP", 
    "_arenaVisitor", 
    "_ctrlMode", 
    "_ctrlVehicleID", 
    "_delEntry", 
    "_invoke", 
    "_isInArcadeMode", 
    "_isInArtyMode", 
    "_isInFreeCamMode", 
    "_isInPostmortemMode", 
    "_isInRespawnDeath", 
    "_isInStrategicMode", 
    "_isInVideoMode", 
    "_isVehicleSelection", 
    "_move", 
    "_playSound2D", 
    "_setActive", 
    "_setMatrix", 
    "applyNewSize", 
    "fini", 
    "init", 
    "initControlMode", 
    "onMinimapClicked", 
    "sessionProvider", 
    "setSettings", 
    "settingsCore", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._delEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInArcadeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInArtyMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInFreeCamMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInPostmortemMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInRespawnDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInStrategicMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInVideoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isVehicleSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._move

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._playSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.initControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_StaticDeathZoneVisual__getCurrentColor", 
    "_StaticDeathZoneVisual__onSettingsChanged", 
    "_drawBorders", 
    "_hideBorders", 
    "_onArenaBorderTypeChanged", 
    "_onAvatarReady", 
    "_onEntityActiveChanged", 
    "_removeBorders", 
    "_spaceID", 
    "_updateBorderDrawType", 
    "getClosestPoint", 
    "getClosestPointInverted", 
    "getDimensions", 
    "getPolygon", 
    "hide", 
    "onDestroy", 
    "onHideDeathZone", 
    "onShowDeathZone", 
    "resize", 
    "sessionProvider", 
    "settingsCore", 
    "show"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._StaticDeathZoneVisual__getCurrentColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, colorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._StaticDeathZoneVisual__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._drawBorders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._hideBorders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onArenaBorderTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onEntityActiveChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._removeBorders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._updateBorderDrawType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDrawType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getClosestPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getClosestPointInverted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getDimensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getPolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.onHideDeathZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.onShowDeathZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.resize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, size, rotation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap._BASE_PING_RANGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

63

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap._C_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap._LOCATION_PING_RANGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.findMarkerEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.getVehicleRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.makeMousePositionToEpicWorldPosition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__calculateMarkerScale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__addStaticMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__checkMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.applyNewSize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__delStaticMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._setupPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.setEntryParameters (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._getSafeZoneScale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.getVisualBounds (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.changeMinimapZoom (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.setMinimapCenterEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._onShowDeathZone (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._createFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._processMinimapSize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.invoke (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.setMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.deleteMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.createMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.setActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.SimpleMinimapPingPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._replyPing3DMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._processReplyCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__handleKeyUpEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._processCommandByPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getNearestLocationIDForPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DGoingToPing (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._setupKeyBindingEvents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__handleKeyDownEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getClickPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DPingBases (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__haveHintsLeft (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.getHintSection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.onMinimapClicked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getIdByBaseNumber (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.updateControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DSPGAimArea (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._specialMinimapCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap - **IMPORTS** -> GUI (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin._CenteredPersonalEntriesPlugin__centerMapBasedOnMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin._getPostmortemCenterEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin._onShowDeathZone (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin._setMinimapCenter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MINIMAP_SCALE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ReplyState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ReplyState - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ReplyState._member_type_ (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMarkerComponentNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin._addEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.getID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.getMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.setActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.setMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.isActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap - **IMPORTS** -> Math (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getClickPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getIdByBaseNumber (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._make3DPingEntity (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._processCommandByPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getNearestMarkerEntity (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.AreaStaticMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin._addEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.setHasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.hasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.setIsReplied (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getBCMarkerType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getIsReplied (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getTargetID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._move (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.setSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInPostmortemMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInVideoMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.updateControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._setActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInStrategicMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.applyNewSize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInArcadeMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._invoke (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInRespawnDeath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.updateSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.onMinimapClicked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.initControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._setMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isVehicleSelection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInFreeCamMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._delEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._playSound2D (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._addEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInArtyMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **INHERITS** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.setShowMinimapHP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getGuiPropsName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateArenaInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getDisplayedName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getIsObserver (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getSymbolName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._skipMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._setVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getPlayerVehicleID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updatePositions (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.getVehiclePosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._hideVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._notifyVehicleAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._showVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._convertSettingToFeatures (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._setInAoI (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.setSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin._EquipmentsPlugin__onEquipmentMarkerShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin._getSymbolFromMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin.onMinimapClicked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin._onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin._getDisplayedVehicleClassTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._addEntryEx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._getMarkerFromTargetID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.setEntryParameters (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.setHasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._LSAreaMarkerEntriesPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._LSAreaMarkerEntriesPlugin__checkReplayFeedback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.createMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap._C_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicTeleportPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin._getClickPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin - **INHERITS** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.EquipmentsPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin._getSymbolFromMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType._member_type_ (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType.getEnumValueByName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.show (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.onShowDeathZone (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getDimensions (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._hideBorders (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._updateBorderDrawType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._removeBorders (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getPolygon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getClosestPointInverted (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.resize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._spaceID (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.hide (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.onHideDeathZone (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onEntityActiveChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._drawBorders (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onArenaBorderTypeChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getClosestPoint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._StaticDeathZoneVisual__getCurrentColor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._StaticDeathZoneVisual__onSettingsChanged (Runtime class dictionary)