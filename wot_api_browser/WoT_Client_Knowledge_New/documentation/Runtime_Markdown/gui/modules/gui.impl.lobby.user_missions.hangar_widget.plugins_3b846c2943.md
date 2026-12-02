# gui.impl.lobby.user_missions.hangar_widget.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.plugins
- **Objects:** 18
- **Updated:** 2026-12-02 11:13:44

## Objects

### gui.impl.lobby.user_missions.hangar_widget.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/plugins/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "IMissionsContainerService", 
    "IUserMissionPlugin", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService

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

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.getSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sliderId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.getVisiblePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.isPluginVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.onSlideChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSlide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.setPluginVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PLUGIN_DESTROY_DELAY", 
    "_missionsContainerService", 
    "_onUpdate", 
    "_pendingDestroyCallbackId", 
    "_performUpdate", 
    "cancelPendingUpdates", 
    "getDependencies", 
    "getPathToResource", 
    "getViewAlias", 
    "isPluginEnabled", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin._performUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.cancelPendingUpdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.isPluginEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.cancelPendingUpdates (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin._onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.getDependencies (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.isPluginEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IUserMissionPlugin._performUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.getVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.setPluginVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.getSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.plugins.IMissionsContainerService.isPluginVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.plugins - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.plugins - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)