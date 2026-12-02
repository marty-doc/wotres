# gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service
- **Objects:** 46
- **Updated:** 2026-12-02 11:13:49

## Objects

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "Event", 
    "IMissionsContainerService", 
    "ISettingsCore", 
    "MissionsContainerService", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "collectUserMissionPlugins", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService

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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.getSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sliderId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.getVisiblePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.isPluginVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.onSlideChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSlide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.setPluginVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_collectPlugins", 
    "_hidePlugin", 
    "_showPlugin", 
    "_updateVisiblePlugins", 
    "finalize", 
    "getSelectedSlide", 
    "getVisiblePlugins", 
    "isPluginVisible", 
    "onSlideChanged", 
    "setPluginVisibility", 
    "settingsCore"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._collectPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._hidePlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._showPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._updateVisiblePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.getSelectedSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sliderId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.getVisiblePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.isPluginVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.onSlideChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSlide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.setPluginVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.collectUserMissionPlugins

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._collectPlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._hidePlugin (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.getVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.setPluginVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._updateVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.getSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._showPlugin (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.isPluginVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.getVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.setPluginVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.getSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.isPluginVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service - **IMPORTS** -> Event (Runtime module namespace reference)