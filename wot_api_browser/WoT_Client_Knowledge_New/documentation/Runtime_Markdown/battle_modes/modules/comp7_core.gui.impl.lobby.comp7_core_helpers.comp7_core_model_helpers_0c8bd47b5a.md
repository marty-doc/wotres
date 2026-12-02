# comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers
- **Objects:** 16
- **Updated:** 2026-12-02 10:58:33

## Objects

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_model_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "PrimeTimeStatus", 
    "_SeasonPresenter", 
    "_getCurrentSeason", 
    "_getNextSeason", 
    "_getPreannouncedSeason", 
    "_getPrevSeason", 
    "absolute_import", 
    "comp7_core_shared", 
    "getSeasonNameEnum", 
    "getServerUTCTime", 
    "getValidSeason", 
    "isModeForcedDisabled", 
    "round_py2_style_int", 
    "setScheduleInfo", 
    "setSeasonInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SeasonPresenter__getSeasonState", 
    "setSeasonInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter._SeasonPresenter__getSeasonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (modeController, season, seasonStateClazz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter.setSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, modeController, seasonStateClazz, seasonNameClazz, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._getCurrentSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeController)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._getNextSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeController)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._getPreannouncedSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeController)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._getPrevSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeController)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.getSeasonNameEnum

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.getValidSeason

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.isModeForcedDisabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (status, modeController)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.setScheduleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, modeController, calendarDayTooltipID, seasonStateClazz, yearStateClazz, seasonNameClazz)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.setSeasonInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers - **IMPORTS** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_shared (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter._SeasonPresenter__getSeasonState (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers._SeasonPresenter.setSeasonInfo (Runtime class dictionary)
- comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)