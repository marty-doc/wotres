# gui.impl.lobby.page.notifications_center_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.notifications_center_presenter
- **Objects:** 38
- **Updated:** 2026-12-02 11:12:48

## Objects

### gui.impl.lobby.page.notifications_center_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/notifications_center_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "NotificationMVC", 
    "NotificationPriorityLevel", 
    "NotificationsCenterModel", 
    "NotificationsCenterPresenter", 
    "ViewComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getHasImportantNotification", 
    "getNewNotificationsCount", 
    "setHasImportantNotification", 
    "setNewNotificationsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel.getHasImportantNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel.getNewNotificationsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel.setHasImportantNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel.setNewNotificationsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_NotificationsCenterPresenter__onNotificationReceived", 
    "_NotificationsCenterPresenter__onNotifiedMessagesCountChange", 
    "_NotificationsCenterPresenter__updateNotifiedMessagesCount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotificationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotifiedMessagesCountChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter._NotificationsCenterPresenter__updateNotifiedMessagesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent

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

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

### gui.impl.lobby.page.notifications_center_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.notifications_center_presenter.ViewComponent"
}

## Relationships

- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter._NotificationsCenterPresenter__updateNotifiedMessagesCount (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotifiedMessagesCountChange (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter._initialize (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterPresenter._NotificationsCenterPresenter__onNotificationReceived (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.notifications_center_presenter.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter - **IMPORTS** -> notification.NotificationMVC (Runtime module namespace reference)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel.setHasImportantNotification (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel.getNewNotificationsCount (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel.setNewNotificationsCount (Runtime class dictionary)
- gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel - **DECLARES_METHOD** -> gui.impl.lobby.page.notifications_center_presenter.NotificationsCenterModel.getHasImportantNotification (Runtime class dictionary)