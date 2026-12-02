# gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection
- **Objects:** 15
- **Updated:** 2026-12-02 11:01:43

## Objects

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAchievementSection.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IRaresCache", 
    "ProfileAchievementSection", 
    "ProfileAchievementSectionMeta", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "onImageReceived", 
    "onTextReceived", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getAchievementImageUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getImageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.isLocallyLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listOfIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_disposeRequester", 
    "_onRareImageReceived", 
    "rareAchievesCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection._disposeRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection._onRareImageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, rareID, imageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setRareAchievementDataS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta.as_setRareAchievementDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rareID, rareIconId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getImageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getHeroInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta.as_setRareAchievementDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection - **INHERITS** -> gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection._disposeRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection._onRareImageReceived (Runtime class dictionary)