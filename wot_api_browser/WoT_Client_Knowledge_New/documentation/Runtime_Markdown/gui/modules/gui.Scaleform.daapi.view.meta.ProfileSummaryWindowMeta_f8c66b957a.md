# gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta
- **Objects:** 15
- **Updated:** 2026-12-02 11:03:04

## Objects

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/ProfileSummaryWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ProfileSummary", 
    "ProfileSummaryWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ProfileSummary__dossierResyncHandler", 
    "_ProfileSummary__updateUserInfo", 
    "_addDogTagInfo", 
    "_dispose", 
    "_getInitData", 
    "_populate", 
    "_sendAccountData", 
    "_triggerDogTagFlameSound", 
    "_webCtrl", 
    "itemsCache", 
    "setActive"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._ProfileSummary__dossierResyncHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._ProfileSummary__updateUserInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._addDogTagInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, dogTag, playerName, clanProfile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._getInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._sendAccountData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._triggerDogTagFlameSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setClanDataS", 
    "as_setClanEmblemS", 
    "openClanStatistic"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileSummary.ProfileSummary"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.as_setClanDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.as_setClanEmblemS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.openClanStatistic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileSummary.ProfileSummary (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.as_setClanEmblemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.openClanStatistic (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.as_setClanDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary - **INHERITS** -> gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._triggerDogTagFlameSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._addDogTagInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._ProfileSummary__dossierResyncHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._ProfileSummary__updateUserInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._getInitData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._sendAccountData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary.setActive (Runtime class dictionary)