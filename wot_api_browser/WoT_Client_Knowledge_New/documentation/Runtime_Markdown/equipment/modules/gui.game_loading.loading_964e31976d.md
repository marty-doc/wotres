# gui.game_loading.loading

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.loading
- **Objects:** 37
- **Updated:** 2026-12-02 11:05:40

## Objects

### gui.game_loading.loading

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/loading.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "GameLoadingPreferences", 
    "GameLoadingSettings", 
    "GameLoadingStateMachine", 
    "LOG_CURRENT_EXCEPTION", 
    "WWISE", 
    "_g_Loader", 
    "_logger", 
    "game_loading_bindings", 
    "getLoader", 
    "initialize", 
    "inspect", 
    "loggers", 
    "startSound", 
    "step", 
    "tick", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingPreferences

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_gameLoadingPrefs", 
    "getLoadingMax", 
    "setLoadingMax"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingPreferences.getLoadingMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slideID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingPreferences"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingPreferences.setLoadingMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slideID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingPreferences"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ageRatingPath", 
    "_getAgeRatingPath", 
    "_getLoadingTypeSection", 
    "_getStateViewSettings", 
    "_lang", 
    "_settings", 
    "getCdnCacheDefaults", 
    "getClientLoadingStateViewSettings", 
    "getLoginNextSlideDuration", 
    "getLoginStateViewSettings", 
    "getLogos", 
    "getPlayerLoadingStateViewSettings", 
    "getProgressMilestones", 
    "getProgressSettingsByType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingSettings._getAgeRatingPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingSettings._getLoadingTypeSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadingType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.game_loading.loading.GameLoadingSettings._getStateViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingSettings.getCdnCacheDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingSettings.getClientLoadingStateViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** User Interface, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingSettings.getLoginNextSlideDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingSettings.getLoginStateViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingSettings.getLogos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingSettings.getPlayerLoadingStateViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingSettings.getProgressMilestones

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadingType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingSettings.getProgressSettingsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadingType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.loading.GameLoadingStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Node__counter", 
    "_cdnImages", 
    "_isGameLoadingComplete", 
    "_logos", 
    "configure", 
    "idle", 
    "isGameLoadingComplete", 
    "isLoading", 
    "loginScreen", 
    "onConnected", 
    "onDisconnected", 
    "playerLoading", 
    "post", 
    "setGameLoadingComplete", 
    "stop", 
    "tick", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferences, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.loading.GameLoadingStateMachine.idle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.isGameLoadingComplete

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.isLoading

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.loginScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.playerLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.setGameLoadingComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.GameLoadingStateMachine.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.loading.GameLoadingStateMachine.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.loading.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.game_loading.loading._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.game_loading.loading.getLoader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_loading.loading.initialize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (preferences, settings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_loading.loading.startSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface

### gui.game_loading.loading.step

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_loading.loading.tick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stepNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Timers and Scheduling

## Relationships

- gui.game_loading.loading - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.loading - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.game_loading.loading - **IMPORTS** -> inspect (Runtime module namespace reference)
- gui.game_loading.loading.GameLoadingPreferences - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.loading.GameLoadingPreferences - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingPreferences.setLoadingMax (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingPreferences - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingPreferences.getLoadingMax (Runtime class dictionary)
- gui.game_loading.loading - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.loading.GameLoadingSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings.getProgressMilestones (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings.getCdnCacheDefaults (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings.getPlayerLoadingStateViewSettings (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings.getLogos (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings.getClientLoadingStateViewSettings (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings._getLoadingTypeSection (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings.getProgressSettingsByType (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings._getStateViewSettings (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings.getLoginNextSlideDuration (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings._getAgeRatingPath (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingSettings.getLoginStateViewSettings (Runtime class dictionary)
- gui.game_loading.loading - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.loading - **IMPORTS** -> game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.loading.GameLoadingStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_PROPERTY** -> gui.game_loading.loading.GameLoadingStateMachine.isGameLoadingComplete (Runtime property descriptor)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.configure (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.stop (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.onDisconnected (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_PROPERTY** -> gui.game_loading.loading.GameLoadingStateMachine.isLoading (Runtime property descriptor)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.onConnected (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.post (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.tick (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.wait (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.setGameLoadingComplete (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.idle (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.playerLoading (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.loading.GameLoadingStateMachine.loginScreen (Runtime class dictionary)