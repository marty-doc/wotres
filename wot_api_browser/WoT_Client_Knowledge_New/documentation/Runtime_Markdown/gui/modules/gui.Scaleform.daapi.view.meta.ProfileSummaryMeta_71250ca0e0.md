# gui.Scaleform.daapi.view.meta.ProfileSummaryMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.ProfileSummaryMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:03:04

## Objects

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/ProfileSummaryMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ProfileAchievementSection", 
    "ProfileSummaryMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection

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

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection._disposeRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection._onRareImageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, rareID, imageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setUserDataS", 
    "getGlobalRating"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta.as_setUserDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta.getGlobalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta.getGlobalRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta.as_setUserDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection - **INHERITS** -> gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection._disposeRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection._onRareImageReceived (Runtime class dictionary)