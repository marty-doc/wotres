# gui.impl.lobby.page.contacts_list_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.contacts_list_presenter
- **Objects:** 74
- **Updated:** 2026-12-02 11:12:46

## Objects

### gui.impl.lobby.page.contacts_list_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/contacts_list_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ContactsListModel", 
    "ContactsListPresenter", 
    "FriendsFindCriteria", 
    "MessengerStorageDescriptor", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "UsersStorage", 
    "ViewComponent", 
    "absolute_import", 
    "g_messengerEvents", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getContactsCount", 
    "setContactsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ContactsListModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListModel.getContactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ContactsListModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListModel.setContactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ContactsListModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ContactsListPresenter__onUserActionReceived", 
    "_ContactsListPresenter__onUserStatusUpdated", 
    "_ContactsListPresenter__onUsersListReceived", 
    "_ContactsListPresenter__updateContactsCount", 
    "_ContactsListPresenter__usersStorage", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._ContactsListPresenter__onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._ContactsListPresenter__onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._ContactsListPresenter__onUsersListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._ContactsListPresenter__updateContactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.FriendsFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### gui.impl.lobby.page.contacts_list_presenter.MessengerStorageDescriptor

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### gui.impl.lobby.page.contacts_list_presenter.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### gui.impl.lobby.page.contacts_list_presenter.USER_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

### gui.impl.lobby.page.contacts_list_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.contacts_list_presenter.ViewComponent"
}

## Relationships

- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.page.contacts_list_presenter.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.FriendsFindCriteria - **INHERITS** -> messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getGroups (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.reduce (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.all (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getUser (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.removeUser (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getCount (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.removeTags (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.setUser (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.isClanMember (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage._getCachedData (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage._setCachedData (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.addUser (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.clear (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getList (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.switch (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.UsersStorage - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListModel - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ContactsListModel.getContactsCount (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListModel - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ContactsListModel.setContactsCount (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListModel - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ContactsListModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._ContactsListPresenter__onUsersListReceived (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._ContactsListPresenter__updateContactsCount (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._ContactsListPresenter__onUserStatusUpdated (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.ContactsListPresenter._ContactsListPresenter__onUserActionReceived (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.page.contacts_list_presenter.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.contacts_list_presenter.USER_TAG - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.USER_TAG - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.USER_TAG - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.impl.lobby.page.contacts_list_presenter.USER_TAG - **DECLARES_METHOD** -> gui.impl.lobby.page.contacts_list_presenter.USER_TAG.filterClosedContactsTags (Runtime class dictionary)