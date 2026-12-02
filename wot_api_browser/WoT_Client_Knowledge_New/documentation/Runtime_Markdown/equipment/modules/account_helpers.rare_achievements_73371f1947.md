# account_helpers.rare_achievements

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.rare_achievements
- **Objects:** 7
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.rare_achievements

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/rare_achievements.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "ResMgr", 
    "absolute_import", 
    "functools", 
    "getRareAchievementImage", 
    "getRareAchievementImageBig", 
    "getRareAchievementImageUrl", 
    "getRareAchievementText"
  ]
}

**Additional Topics:** Progression and Economy

### account_helpers.rare_achievements.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Progression and Economy

### account_helpers.rare_achievements.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### account_helpers.rare_achievements.getRareAchievementImage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievementId, onImageLoadedCallback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### account_helpers.rare_achievements.getRareAchievementImageBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievementId, onImageLoadedCallback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### account_helpers.rare_achievements.getRareAchievementImageUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (urlName, achievementId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### account_helpers.rare_achievements.getRareAchievementText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lang, achievementId, onTextLoadedCallback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Progression and Economy

## Relationships

- account_helpers.rare_achievements - **IMPORTS** -> functools (Runtime module namespace reference)
- account_helpers.rare_achievements - **IMPORTS** -> ResMgr (Runtime module namespace reference)