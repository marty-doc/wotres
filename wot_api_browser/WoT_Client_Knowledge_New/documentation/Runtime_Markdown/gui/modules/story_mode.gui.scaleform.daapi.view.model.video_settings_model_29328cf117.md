# story_mode.gui.scaleform.daapi.view.model.video_settings_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.scaleform.daapi.view.model.video_settings_model
- **Objects:** 12
- **Updated:** 2026-12-02 11:23:01

## Objects

### story_mode.gui.scaleform.daapi.view.model.video_settings_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/model/video_settings_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "INTRO_VIDEO_SETTINGS_PATH", 
    "OUTRO_VIDEO_SETTINGS_PATH", 
    "ResMgr", 
    "SoundEventsModel", 
    "SoundEventsSchema", 
    "SoundModel", 
    "SoundSchema", 
    "VideoModel", 
    "VideoSettingsModel", 
    "absolute_import", 
    "fields", 
    "getIntroVideoSettings", 
    "getOutroVideoSettings", 
    "introVideoSchema", 
    "models", 
    "schemas", 
    "section2dict", 
    "soundEventsSchema", 
    "typing", 
    "validate", 
    "videoSchema"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.INTRO_VIDEO_SETTINGS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/gui/intro_video.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.OUTRO_VIDEO_SETTINGS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/gui/outro_video.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "story_mode_common.configs.sounds_schema.SoundModel"
  ]
}

**Additional Topics:** Sound and Audio

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "story_mode_common.configs.sounds_schema.SoundSchema"
  ]
}

**Additional Topics:** Sound and Audio

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "group", 
    "start", 
    "state", 
    "stop"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.VideoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "id", 
    "music", 
    "playSoundOnClose", 
    "videoPath", 
    "vo"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.VideoSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "missions"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.getIntroVideoSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.getOutroVideoSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.scaleform.daapi.view.model.video_settings_model.soundEventsSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsSchema"
}

**Additional Topics:** Sound and Audio

## Relationships

- story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsSchema - **INHERITS** -> story_mode_common.configs.sounds_schema.SoundSchema (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsModel - **INHERITS** -> story_mode_common.configs.sounds_schema.SoundModel (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model - **IMPORTS** -> section2dict (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model.VideoModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model - **EXPOSES_RUNTIME_INSTANCE** -> story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundEventsSchema (Instance found in module global namespace)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model.SoundModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.model.video_settings_model.VideoSettingsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)