# gui.Scaleform.daapi.view.meta.ProfileAwardsMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.ProfileAwardsMeta
- **Objects:** 6
- **Updated:** 2026-12-02 11:03:03

## Objects

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/ProfileAwardsMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ProfileAchievementSection", 
    "ProfileAwardsMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection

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

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection._disposeRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection"
}

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection._onRareImageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, rareID, imageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection"
}

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAwardsMeta.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection - **INHERITS** -> gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection._disposeRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.ProfileAwardsMeta.ProfileAchievementSection._onRareImageReceived (Runtime class dictionary)