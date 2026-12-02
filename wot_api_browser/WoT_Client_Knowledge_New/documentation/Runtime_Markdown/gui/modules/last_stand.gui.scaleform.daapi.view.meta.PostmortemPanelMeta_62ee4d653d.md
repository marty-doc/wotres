# last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta
- **Objects:** 40
- **Updated:** 2026-12-02 11:21:31

## Objects

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/PostmortemPanelMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PostmortemPanel", 
    "PostmortemPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel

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

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__isSimpleDeathCam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillCamStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killCamState, totalSceneDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogCheat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deadReasonInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogTagSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerState, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, usedComponents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVictimDogTagSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dogTagInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__setPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._buildDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dogTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._deathInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._hasBonusCap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeKillerVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeReasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deathInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._preloadDTImages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setDeadReasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, reason, showVehicle, vehLvl, vehImg, vehClass, vehName, killerUserVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setHealthPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showOwnDeathInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.changeCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerInPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerOutPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onVictimDogTagInPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setCanExitS", 
    "as_setHintDescrS", 
    "as_setHintTitleS", 
    "as_showRespawnIconS", 
    "as_showSpectatorPanelS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setCanExitS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintDescrS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintTitleS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showRespawnIconS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showSpectatorPanelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel.PostmortemPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintDescrS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showRespawnIconS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_showSpectatorPanelS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setCanExitS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanelMeta.as_setHintTitleS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.postmortem_panel._SummaryPostmortemPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showOwnDeathInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onUsedComponentsUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__isSimpleDeathCam (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVictimDogTagSet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._updateVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._deathInfoReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onVictimDogTagInPlaySound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerOutPlaySound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogCheat (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setDeadReasonInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeReasonInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onRespawnBaseMoving (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillerDogTagSet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.changeCtrlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__setPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel.onDogTagKillerInPlaySound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._showPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._buildDogTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._makeKillerVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._preloadDTImages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onMarkerDisplayChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._setHealthPercent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._PostmortemPanel__onKillCamStateChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.PostmortemPanelMeta.PostmortemPanel._hasBonusCap (Runtime class dictionary)