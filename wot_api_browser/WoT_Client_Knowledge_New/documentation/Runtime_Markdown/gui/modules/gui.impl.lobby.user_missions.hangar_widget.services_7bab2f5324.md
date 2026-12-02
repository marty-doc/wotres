# gui.impl.lobby.user_missions.hangar_widget.services

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.services
- **Objects:** 40
- **Updated:** 2026-12-02 11:13:47

## Objects

### gui.impl.lobby.user_missions.hangar_widget.services

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IBattlePassService", 
    "IEventsService", 
    "IGlobalListener", 
    "IMissionsContainerService", 
    "IMissionsService", 
    "IPersonalMissionsService", 
    "IUserMissionWidgetService", 
    "absolute_import", 
    "battle_pass_service", 
    "events_service", 
    "missions_container_service", 
    "missions_service", 
    "service_events", 
    "typing", 
    "user_mission_widget_service"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "finalize", 
    "isVisible", 
    "onBattlePassChanged", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getSelectedSlide", 
    "getVisiblePlugins", 
    "isPluginVisible", 
    "onHidePlugin", 
    "onShowPlugin", 
    "onSlideChanged", 
    "setPluginVisibility"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.getSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sliderId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.getVisiblePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.isPluginVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.onSlideChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSlide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.setPluginVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "finalize", 
    "isVisible", 
    "onMissionsChanged", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clearWidgetQuestIDMarkedAsNew", 
    "getWidgetQuestIDMarkedAsNew", 
    "onPersonalMissionsChanged", 
    "onServicePMSyncCompleted", 
    "onWidgetQuestIDMarkedAsNew", 
    "setWidgetQuestIDMarkedAsNew"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.clearWidgetQuestIDMarkedAsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.getWidgetQuestIDMarkedAsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.setWidgetQuestIDMarkedAsNew

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.getVisibleGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.isGroupVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.setGroupVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.getWidgetQuestIDMarkedAsNew (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.setWidgetQuestIDMarkedAsNew (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IPersonalMissionsService.clearWidgetQuestIDMarkedAsNew (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.getVisibleGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.isGroupVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IUserMissionWidgetService.setGroupVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_service (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.services.events_service (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.services.service_events (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.getVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.setPluginVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.getSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService.isPluginVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.services.user_mission_widget_service (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.IEventsService - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.IEventsService.isAvailable (Runtime property descriptor)