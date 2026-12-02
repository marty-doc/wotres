# messenger.ext.filters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.ext.filters
- **Objects:** 29
- **Updated:** 2026-12-02 11:21:44

## Objects

### messenger.ext.filters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/ext/filters/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "MessageFiltersChain", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "absolute_import", 
    "chain", 
    "collection", 
    "g_settings"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.ext.filters.MessageFiltersChain

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MessageFiltersChain__ms_onUserPreferencesUpdated", 
    "_MessageFiltersChain__pc_onAccountAttrsChanged", 
    "fini", 
    "init", 
    "playerCtx"
  ], 
  "bases": [
    "messenger.ext.filters.chain.FiltersChain"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.MessageFiltersChain._MessageFiltersChain__ms_onUserPreferencesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.MessageFiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.MessageFiltersChain._MessageFiltersChain__pc_onAccountAttrsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.MessageFiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.MessageFiltersChain.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.MessageFiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.MessageFiltersChain.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.MessageFiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.ext.filters.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.MessengerStorageDescriptor"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.ext.filters.PlayerCtxStorage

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

### messenger.ext.filters.PlayerCtxStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.addDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.getCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.hasDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.isChatAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.isGameAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.setBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.setCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.PlayerCtxStorage.setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

## Relationships

- messenger.ext.filters.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.ext.filters.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.ext.filters.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.ext.filters - **IMPORTS** -> messenger.ext.filters.chain (Runtime module namespace reference)
- messenger.ext.filters.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.ext.filters.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.ext.filters.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.ext.filters - **IMPORTS** -> messenger.ext.filters.collection (Runtime module namespace reference)
- messenger.ext.filters.MessageFiltersChain - **INHERITS** -> messenger.ext.filters.chain.FiltersChain (Runtime class __bases__)
- messenger.ext.filters.MessageFiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.MessageFiltersChain.fini (Runtime class dictionary)
- messenger.ext.filters.MessageFiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.MessageFiltersChain._MessageFiltersChain__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.ext.filters.MessageFiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.MessageFiltersChain.init (Runtime class dictionary)
- messenger.ext.filters.MessageFiltersChain - **DECLARES_METHOD** -> messenger.ext.filters.MessageFiltersChain._MessageFiltersChain__pc_onAccountAttrsChanged (Runtime class dictionary)
- messenger.ext.filters - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)