# gui.shared.utils.RareAchievementsCache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.RareAchievementsCache
- **Objects:** 34
- **Updated:** 2026-12-02 11:17:22

## Objects

### gui.shared.utils.RareAchievementsCache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/RareAchievementsCache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "Event", 
    "IMAGE_PATH", 
    "IMAGE_TYPE", 
    "IRaresCache", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "RaresCache", 
    "ResMgr", 
    "URL_NAMES", 
    "absolute_import", 
    "getClientLanguage", 
    "getRareAchievementImage", 
    "getRareAchievementImageBig", 
    "getRareAchievementImageUrl", 
    "getRareAchievementText", 
    "i18n", 
    "lfilter", 
    "partial", 
    "re"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IMAGE_PATH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "IT_180X180", 
    "IT_67X71"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IMAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "IT_180X180", 
    "IT_67X71"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IRaresCache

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

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IRaresCache.getAchievementImageUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IRaresCache.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IRaresCache.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IRaresCache.getHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IRaresCache.getImageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IRaresCache.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IRaresCache.isLocallyLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.IRaresCache.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listOfIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.IRaresCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.RareAchievementsCache.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### gui.shared.utils.RareAchievementsCache.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### gui.shared.utils.RareAchievementsCache.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "RARE_ACHIEVEMENT_ICON_PATTERN", 
    "RARE_ACHIEVEMENT_PATTERN", 
    "RARE_ACHIEVEMENT_PREFIX", 
    "_RaresCache__getRareAchievementID", 
    "_RaresCache__onImageReceived", 
    "_RaresCache__onTextReceived", 
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "request"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.IRaresCache"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__getRareAchievementID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rareName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__onImageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, imgID, imageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__onTextReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rareID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache.getAchievementImageUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache.getHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache.getImageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache.isLocallyLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.RaresCache.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listOfIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.RareAchievementsCache.RaresCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.RareAchievementsCache.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Progression and Economy

### gui.shared.utils.RareAchievementsCache.getRareAchievementImage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievementId, onImageLoadedCallback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.getRareAchievementImageBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievementId, onImageLoadedCallback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.getRareAchievementImageUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (urlName, achievementId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.getRareAchievementText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lang, achievementId, onTextLoadedCallback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.shared.utils.RareAchievementsCache.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.utils.RareAchievementsCache.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.utils.RareAchievementsCache.IMAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.RareAchievementsCache.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.RareAchievementsCache.RaresCache - **INHERITS** -> skeletons.gui.shared.utils.IRaresCache (Runtime class __bases__)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache.getDescription (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__onImageReceived (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache.getTitle (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache.getHeroInfo (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache.request (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache.getImageData (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__getRareAchievementID (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache.getConditions (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.RaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.RaresCache._RaresCache__onTextReceived (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.utils.RareAchievementsCache.IMAGE_PATH - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.RareAchievementsCache.IRaresCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.RareAchievementsCache.IRaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.IRaresCache.getDescription (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.IRaresCache.request (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.IRaresCache.getImageData (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.IRaresCache.getTitle (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.IRaresCache.getConditions (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache.IRaresCache - **DECLARES_METHOD** -> gui.shared.utils.RareAchievementsCache.IRaresCache.getHeroInfo (Runtime class dictionary)
- gui.shared.utils.RareAchievementsCache - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.shared.utils.RareAchievementsCache - **IMPORTS** -> re (Runtime module namespace reference)
- gui.shared.utils.RareAchievementsCache - **IMPORTS** -> Event (Runtime module namespace reference)