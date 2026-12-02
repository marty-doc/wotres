# messenger.storage.PlayerCtxStorage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.storage.PlayerCtxStorage
- **Objects:** 33
- **Updated:** 2026-12-02 11:22:03

## Objects

### messenger.storage.PlayerCtxStorage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/storage/PlayerCtxStorage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "Event", 
    "LOG_WARNING", 
    "PlayerCtxStorage", 
    "SimpleCachedStorage", 
    "WG_GAMES", 
    "absolute_import", 
    "basestring"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.ACCOUNT_ATTR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.addDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.hasDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isChatAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isGameAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getCachedData", 
    "_setCachedData", 
    "clear", 
    "init", 
    "makeRecordInCache", 
    "onRestoredFromCache", 
    "restoreFromCache", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.makeRecordInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.restoreFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### messenger.storage.PlayerCtxStorage.SimpleCachedStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.PlayerCtxStorage.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.WG_GAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "BLITZ", 
    "GENERALS", 
    "MOB", 
    "TANKS", 
    "WARPLANES", 
    "WARSHIPS", 
    "WEB"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### messenger.storage.PlayerCtxStorage.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Social Features and Communication

## Relationships

- messenger.storage.PlayerCtxStorage.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage - **IMPORTS** -> Event (Runtime module namespace reference)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.SimpleCachedStorage._setCachedData (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.SimpleCachedStorage.clear (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.SimpleCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.SimpleCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.SimpleCachedStorage.init (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.SimpleCachedStorage.switch (Runtime class dictionary)
- messenger.storage.PlayerCtxStorage.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.PlayerCtxStorage.SimpleCachedStorage._getCachedData (Runtime class dictionary)