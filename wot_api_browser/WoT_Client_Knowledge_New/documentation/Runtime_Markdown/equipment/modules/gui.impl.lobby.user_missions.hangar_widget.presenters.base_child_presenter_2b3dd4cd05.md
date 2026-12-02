# gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter
- **Objects:** 9
- **Updated:** 2026-12-02 11:13:44

## Objects

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/base_child_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IUserMissionWidgetService", 
    "UserMissionChildPresenter", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "finalize", 
    "getVisibleGroups", 
    "isGroupVisible", 
    "onVisibleGroupsChanged", 
    "setGroupVisibility"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.getVisibleGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.isGroupVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.setGroupVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService"
}

**Additional Topics:** User Interface, Detection and Visibility, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter"
}

**Additional Topics:** User Interface, Detection and Visibility, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.getVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.isGroupVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.IUserMissionWidgetService.setGroupVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)