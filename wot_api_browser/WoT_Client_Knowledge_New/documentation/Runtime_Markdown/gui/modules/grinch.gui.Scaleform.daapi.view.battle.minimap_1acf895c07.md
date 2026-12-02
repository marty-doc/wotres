# grinch.gui.Scaleform.daapi.view.battle.minimap

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.minimap
- **Objects:** 105
- **Updated:** 2026-12-02 11:00:16

## Objects

### grinch.gui.Scaleform.daapi.view.battle.minimap

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ArenaVehiclesPlugin", 
    "BIG_PRESENT_CARRIER_ENTRY", 
    "ClassicMinimapComponent", 
    "GrinchArenaVehiclesPlugin", 
    "GrinchMinimapComponent", 
    "GrinchVehicleEntry", 
    "PLAYER_GUI_PROPS", 
    "PLAYER_TEAMS", 
    "VEHICLE_CLASS", 
    "VEHICLE_LOCATION", 
    "VehicleEntry", 
    "_PLATOON_CLASS_TAGS", 
    "_PLATOON_LABEL_PREFIX", 
    "_PLATOON_TEAMS", 
    "_logger", 
    "absolute_import", 
    "getScoreComponent", 
    "isMastersSlave", 
    "isTurret", 
    "logging", 
    "matrix_factory", 
    "splitVehiclePresentPoints", 
    "typing", 
    "viewitems"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin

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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, isSpotted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, guiLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showHp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevCtrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._convertSettingToFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, previous, settingsType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getDisplayedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getGuiPropsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getIsObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getPlayerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getSymbolName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._hideVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._notifyVehicleAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, entityID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, currH, maxH)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._setInAoI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, isInAoI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._showVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, location)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._skipMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.getVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.setShowMinimapHP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updatePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.BIG_PRESENT_CARRIER_ENTRY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CONTAINER", 
    "SYMBOL", 
    "TRANSFORM_PROPS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_setupPlugins", 
    "getMinimapDimensions", 
    "hasMinimapGrid"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent.getMinimapDimensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent.hasMinimapGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_GrinchArenaVehiclesPlugin__addCarrierEntry", 
    "_GrinchArenaVehiclesPlugin__delCarrierEntry", 
    "_GrinchArenaVehiclesPlugin__findCarrierEntryID", 
    "_GrinchArenaVehiclesPlugin__isBigPresentCarrier", 
    "_GrinchArenaVehiclesPlugin__onVehiclePointsUpdated", 
    "_GrinchArenaVehiclesPlugin__setCarrier", 
    "_GrinchArenaVehiclesPlugin__updateCarrierEntry", 
    "_delEntryEx", 
    "_setActive", 
    "_setMatrix", 
    "_setVehicleInfo", 
    "_showVehicle", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin"
  ]
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__addCarrierEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, matrix, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__delCarrierEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__findCarrierEntryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleEntryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__isBigPresentCarrier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scoreCmp, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__onVehiclePointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__setCarrier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isCarrier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__updateCarrierEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._delEntryEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic, Vehicles

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._showVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, location)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isTurret", 
    "getSpottedAnimation", 
    "setTurret"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry.getSpottedAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pool)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry.setTurret

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VEHICLE_CLASS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": []
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VEHICLE_LOCATION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AOI", 
    "AOI_TO_FAR", 
    "FAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_classTag", 
    "_guiLabel", 
    "_isAlive", 
    "_isEnemy", 
    "_isInAoI", 
    "_location", 
    "_spottedCount", 
    "_spottedTime", 
    "getActualSpottedCount", 
    "getClassTag", 
    "getGUILabel", 
    "getLocation", 
    "getSpottedAnimation", 
    "isAlive", 
    "isEnemy", 
    "isInAoI", 
    "setAlive", 
    "setGUILabel", 
    "setInAoI", 
    "setLocation", 
    "setVehicleInfo", 
    "updatePosition", 
    "wasSpotted"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getActualSpottedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getGUILabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getLocation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getSpottedAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pool)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isInAoI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setGUILabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setInAoI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInAoI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setLocation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, location)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnemy, guiLabel, classTag, isAlive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

**Additional Topics:** Vehicles

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.updatePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.wasSpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap._PLATOON_LABEL_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch_platoon_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap._logger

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

### grinch.gui.Scaleform.daapi.view.battle.minimap.getScoreComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.isMastersSlave

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.isTurret

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.splitVehiclePresentPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (presents)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getLocation (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isAlive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setLocation (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isInAoI (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setGUILabel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getSpottedAnimation (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getGUILabel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.updatePosition (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setInAoI (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setAlive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isEnemy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.wasSpotted (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getActualSpottedCount (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getClassTag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry.getSpottedAnimation (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry.setTurret (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.BIG_PRESENT_CARRIER_ENTRY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VEHICLE_LOCATION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap - **IMPORTS** -> gui.battle_control.matrix_factory (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.minimap - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent._setupPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent.getMinimapDimensions (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent.hasMinimapGrid (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__isBigPresentCarrier (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__addCarrierEntry (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._delEntryEx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__setCarrier (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__updateCarrierEntry (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__findCarrierEntryID (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._showVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setMatrix (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__delCarrierEntry (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **INHERITS** -> gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.setShowMinimapHP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateControlMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getGuiPropsName (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateArenaInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getDisplayedName (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getIsObserver (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getSymbolName (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._skipMarker (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.addVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._setVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getPlayerVehicleID (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updatePositions (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.getVehiclePosition (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._hideVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._notifyVehicleAdded (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._showVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._convertSettingToFeatures (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._setInAoI (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateVehiclesInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.setSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent._setupPlugins (Runtime class dictionary)