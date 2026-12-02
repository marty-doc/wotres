# gui.hangar_cam_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.hangar_cam_settings
- **Objects:** 7
- **Updated:** 2026-12-02 11:05:55

## Objects

### gui.hangar_cam_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_cam_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "HANGAR_CAM_PERIODS", 
    "HangarCamPeriodSetting", 
    "OPTIONS", 
    "absolute_import", 
    "convertSettingToFeatures"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_cam_settings.HangarCamPeriodSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "OPTIONS", 
    "_getOptions", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageAccountSetting"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_cam_settings.HangarCamPeriodSetting.OPTIONS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cam_settings.HangarCamPeriodSetting"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_cam_settings.HangarCamPeriodSetting._getOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cam_settings.HangarCamPeriodSetting"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_cam_settings.HangarCamPeriodSetting.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cam_settings.HangarCamPeriodSetting"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_cam_settings.OPTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HANGAR_CAM_TYPES", 
    "NEVER", 
    "TYPE0", 
    "TYPE1", 
    "TYPE2"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.hangar_cam_settings.convertSettingToFeatures

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.hangar_cam_settings.OPTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.hangar_cam_settings.HangarCamPeriodSetting - **INHERITS** -> account_helpers.settings_core.options.StorageAccountSetting (Runtime class __bases__)
- gui.hangar_cam_settings.HangarCamPeriodSetting - **DECLARES_METHOD** -> gui.hangar_cam_settings.HangarCamPeriodSetting._getOptions (Runtime class dictionary)
- gui.hangar_cam_settings.HangarCamPeriodSetting - **DECLARES_METHOD** -> gui.hangar_cam_settings.HangarCamPeriodSetting.getDefaultValue (Runtime class dictionary)
- gui.hangar_cam_settings.HangarCamPeriodSetting - **DECLARES_METHOD** -> gui.hangar_cam_settings.HangarCamPeriodSetting.OPTIONS (Runtime class dictionary)