# messenger.ext.filters.collection

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.ext.filters.collection
- **Objects:** 69
- **Updated:** 2026-12-02 11:21:44

## Objects

### messenger.ext.filters.collection

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/ext/filters/collection.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BigWorld", 
    "ChinaMessageFilter", 
    "ColoringObsceneLanguageFilter", 
    "DomainNameFilter", 
    "FloodFilter", 
    "GUI_SETTINGS", 
    "HtmlEscapeFilter", 
    "IIncomingMessageFilter", 
    "IOutgoingMessageFilter", 
    "IS_CHINA", 
    "LOG_CURRENT_EXCEPTION", 
    "MESSAGE_FLOOD_COOLDOWN", 
    "MessengerStorageDescriptor", 
    "NormalizeMessageFilter", 
    "ObsceneLanguageFilter", 
    "PostBattleLinksFilter", 
    "SpamFilter", 
    "UsersStorage", 
    "absolute_import", 
    "g_dnDictionary", 
    "g_olDictionary", 
    "g_settings", 
    "getObsceneLanguageFilter", 
    "html", 
    "isCurrentPlayer", 
    "normalized_unicode_trim", 
    "re", 
    "sre_compile"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.ChinaMessageFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.collection.ObsceneLanguageFilter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.ChinaMessageFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.ChinaMessageFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.ColoringObsceneLanguageFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ColoringObsceneLanguageFilter__processBadWord", 
    "filter", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.ext.filters.collection.ColoringObsceneLanguageFilter._ColoringObsceneLanguageFilter__processBadWord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, word)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.ColoringObsceneLanguageFilter"
}

**Additional Topics:** Localization and Text, Platform and System Integration, Social Features and Communication

### messenger.ext.filters.collection.ColoringObsceneLanguageFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.ColoringObsceneLanguageFilter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.ext.filters.collection.DomainNameFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.DomainNameFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.DomainNameFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.FloodFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "filter", 
    "resetHistory"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.FloodFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.FloodFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.FloodFilter.resetHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contactId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.FloodFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.GUI_SETTINGS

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

### messenger.ext.filters.collection.HtmlEscapeFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.HtmlEscapeFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.HtmlEscapeFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.IIncomingMessageFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.IIncomingMessageFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.IIncomingMessageFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.IOutgoingMessageFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.IOutgoingMessageFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.IOutgoingMessageFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.ext.filters.collection.MESSAGE_FLOOD_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.MessengerStorageDescriptor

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

### messenger.ext.filters.collection.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.MessengerStorageDescriptor"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, XML and Game Configuration

### messenger.ext.filters.collection.NormalizeMessageFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IOutgoingMessageFilter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.NormalizeMessageFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.NormalizeMessageFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.ObsceneLanguageFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.ext.filters.collection.ObsceneLanguageFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.ObsceneLanguageFilter"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.ext.filters.collection.PostBattleLinksFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PostBattleLinksFilter__getUrl", 
    "_PostBattleLinksFilter__reSubHandler", 
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.ext.filters.collection.PostBattleLinksFilter._PostBattleLinksFilter__getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.PostBattleLinksFilter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.ext.filters.collection.PostBattleLinksFilter._PostBattleLinksFilter__reSubHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, match)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.PostBattleLinksFilter"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### messenger.ext.filters.collection.PostBattleLinksFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.PostBattleLinksFilter"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.ext.filters.collection.SpamFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.ext.filters.chain.IIncomingMessageFilter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.SpamFilter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.SpamFilter"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.ext.filters.collection.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.ext.filters.collection.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.g_dnDictionary

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.ext.dictionaries.DomainNameDictionary"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.g_olDictionary

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_BasicOLDictionary__nonAlphaNumPattern", 
      "type": "_sre.SRE_Pattern"
    }
  ], 
  "class": "messenger.ext.dictionaries.BasicOLDictionary"
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.getObsceneLanguageFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.ext.filters.collection.isCurrentPlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.ext.filters.collection.normalized_unicode_trim

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Social Features and Communication

## Relationships

- messenger.ext.filters.collection - **EXPOSES_RUNTIME_INSTANCE** -> messenger.ext.dictionaries.DomainNameDictionary (Instance found in module global namespace)
- messenger.ext.filters.collection - **IMPORTS** -> sre_compile (Runtime module namespace reference)
- messenger.ext.filters.collection.NormalizeMessageFilter - **INHERITS** -> messenger.ext.filters.chain.IOutgoingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.NormalizeMessageFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.NormalizeMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.SpamFilter - **INHERITS** -> messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.SpamFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.SpamFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.HtmlEscapeFilter - **INHERITS** -> messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.HtmlEscapeFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.HtmlEscapeFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection - **EXPOSES_RUNTIME_INSTANCE** -> messenger.ext.dictionaries.BasicOLDictionary (Instance found in module global namespace)
- messenger.ext.filters.collection.FloodFilter - **INHERITS** -> messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.FloodFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.FloodFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.FloodFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.FloodFilter.resetHistory (Runtime class dictionary)
- messenger.ext.filters.collection.PostBattleLinksFilter - **INHERITS** -> messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.PostBattleLinksFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.PostBattleLinksFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.PostBattleLinksFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.PostBattleLinksFilter._PostBattleLinksFilter__getUrl (Runtime class dictionary)
- messenger.ext.filters.collection.PostBattleLinksFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.PostBattleLinksFilter._PostBattleLinksFilter__reSubHandler (Runtime class dictionary)
- messenger.ext.filters.collection.ColoringObsceneLanguageFilter - **INHERITS** -> messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.ColoringObsceneLanguageFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.ColoringObsceneLanguageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.ColoringObsceneLanguageFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.ColoringObsceneLanguageFilter._ColoringObsceneLanguageFilter__processBadWord (Runtime class dictionary)
- messenger.ext.filters.collection.IIncomingMessageFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.collection.IIncomingMessageFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.IIncomingMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.IOutgoingMessageFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.collection.IOutgoingMessageFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.IOutgoingMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.ext.filters.collection.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.ext.filters.collection.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.getGroups (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.reduce (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.all (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.getUser (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.removeUser (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.getCount (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.removeTags (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.setUser (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.addUser (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.clear (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.getList (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.switch (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.ext.filters.collection.UsersStorage - **DECLARES_METHOD** -> messenger.ext.filters.collection.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.ext.filters.collection.DomainNameFilter - **INHERITS** -> messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.DomainNameFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.DomainNameFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection - **IMPORTS** -> helpers.html (Runtime module namespace reference)
- messenger.ext.filters.collection.ChinaMessageFilter - **INHERITS** -> messenger.ext.filters.collection.ObsceneLanguageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.ChinaMessageFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.ChinaMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection.ObsceneLanguageFilter - **INHERITS** -> messenger.ext.filters.chain.IIncomingMessageFilter (Runtime class __bases__)
- messenger.ext.filters.collection.ObsceneLanguageFilter - **DECLARES_METHOD** -> messenger.ext.filters.collection.ObsceneLanguageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.collection - **IMPORTS** -> re (Runtime module namespace reference)
- messenger.ext.filters.collection - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- messenger.ext.filters.collection - **IMPORTS** -> BigWorld (Runtime module namespace reference)