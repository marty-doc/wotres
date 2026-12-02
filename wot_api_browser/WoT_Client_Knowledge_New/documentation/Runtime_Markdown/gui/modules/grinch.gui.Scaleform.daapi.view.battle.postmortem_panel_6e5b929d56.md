# grinch.gui.Scaleform.daapi.view.battle.postmortem_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.postmortem_panel
- **Objects:** 38
- **Updated:** 2026-12-02 11:00:17

## Objects

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/postmortem_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GrinchPostmortemPanel", 
    "PostmortemPanel", 
    "R", 
    "absolute_import", 
    "backport", 
    "typing"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_prepareMessage", 
    "_setDeadReasonInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel._prepareMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel._setDeadReasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, reason, showVehicle, vehLvl, vehImg, vehClass, vehName, killerUserVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_PostmortemPanel__healthPercent", 
    "_PostmortemPanel__isColorBlind", 
    "_PostmortemPanel__isSimpleDeathCam", 
    "_PostmortemPanel__onKillCamStateChanged", 
    "_PostmortemPanel__onKillerDogCheat", 
    "_PostmortemPanel__onKillerDogTagSet", 
    "_PostmortemPanel__onMarkerDisplayChanged", 
    "_PostmortemPanel__onPostMortemSwitched", 
    "_PostmortemPanel__onRespawnBaseMoving", 
    "_PostmortemPanel__onSettingsChanged", 
    "_PostmortemPanel__onUsedComponentsUpdated", 
    "_PostmortemPanel__onVehicleStateUpdated", 
    "_PostmortemPanel__onVictimDogTagSet", 
    "_PostmortemPanel__playerInfo", 
    "_PostmortemPanel__setPlayerInfo", 
    "_PostmortemPanel__wasPostmortemInfoHidden", 
    "_addGameListeners", 
    "_buildDogTag", 
    "_deathAlreadySet", 
    "_deathInfoReceived", 
    "_dispose", 
    "_hasBonusCap", 
    "_isInPostmortem", 
    "_isPlayerVehicle", 
    "_makeKillerVO", 
    "_makeReasonInfo", 
    "_maxHealth", 
    "_onVehicleControlling", 
    "_populate", 
    "_preloadDTImages", 
    "_removeGameListeners", 
    "_setDeadReasonInfo", 
    "_setHealthPercent", 
    "_showOwnDeathInfo", 
    "_showPlayerInfo", 
    "_updateVehicleInfo", 
    "changeCtrlMode", 
    "onDogTagKillerInPlaySound", 
    "onDogTagKillerOutPlaySound", 
    "onVictimDogTagInPlaySound"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__isSimpleDeathCam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillCamStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killCamState, totalSceneDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogCheat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deadReasonInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogTagSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerState, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, usedComponents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onVictimDogTagSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__setPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._buildDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._deathInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._hasBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._makeKillerVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._makeReasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deathInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._preloadDTImages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._setDeadReasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, reason, showVehicle, vehLvl, vehImg, vehClass, vehName, killerUserVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._setHealthPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._showOwnDeathInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._showPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.changeCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onDogTagKillerInPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onDogTagKillerOutPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onVictimDogTagInPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.R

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

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel._setDeadReasonInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.GrinchPostmortemPanel._prepareMessage (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._showOwnDeathInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__isSimpleDeathCam (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onSettingsChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onVictimDogTagSet (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._updateVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._deathInfoReceived (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onVictimDogTagInPlaySound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onDogTagKillerOutPlaySound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogCheat (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._setDeadReasonInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._makeReasonInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillerDogTagSet (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.changeCtrlMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._removeGameListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__setPlayerInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._onVehicleControlling (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onPostMortemSwitched (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel.onDogTagKillerInPlaySound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._showPlayerInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._buildDogTag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._makeKillerVO (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._preloadDTImages (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._setHealthPercent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._addGameListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._PostmortemPanel__onKillCamStateChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.postmortem_panel.PostmortemPanel._hasBonusCap (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.postmortem_panel - **IMPORTS** -> typing (Runtime module namespace reference)