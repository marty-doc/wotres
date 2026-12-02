# gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service
- **Objects:** 11
- **Updated:** 2026-12-02 11:13:49

## Objects

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/user_mission_widget_service.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Event", 
    "IUserMissionWidgetService", 
    "UserMissionWidgetService", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService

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

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.getVisibleGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.isGroupVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.setGroupVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService"
}

**Additional Topics:** User Interface, Detection and Visibility, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "finalize", 
    "getVisibleGroups", 
    "isGroupVisible", 
    "setGroupVisibility"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.getVisibleGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.isGroupVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.setGroupVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService"
}

**Additional Topics:** User Interface, Detection and Visibility, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.getVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.isGroupVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.IUserMissionWidgetService.setGroupVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.getVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.isGroupVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service.UserMissionWidgetService.setGroupVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service - **IMPORTS** -> Event (Runtime module namespace reference)