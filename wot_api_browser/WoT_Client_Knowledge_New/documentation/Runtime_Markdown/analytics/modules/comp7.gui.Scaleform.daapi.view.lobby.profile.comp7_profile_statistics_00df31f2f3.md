# comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics
- **Objects:** 21
- **Updated:** 2026-12-02 10:58:02

## Objects

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/comp7_profile_statistics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Comp7ProfileStatistics", 
    "PROFILE_DROPDOWN_KEYS", 
    "ProfileStatistics", 
    "absolute_import", 
    "getBattleHandlers", 
    "getComp7SeasonManagers", 
    "getComp7StatisticsVO"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_makeBattleTypesDropDown", 
    "_setStatisticsVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics._makeBattleTypesDropDown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics._setStatisticsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.PROFILE_DROPDOWN_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "CLAN", 
    "COMP7", 
    "COMPANY", 
    "EPIC_RANDOM", 
    "EQUIPMENT", 
    "FALLOUT", 
    "FORTIFICATIONS", 
    "FORTIFICATIONS_BATTLES", 
    "FORTIFICATIONS_SORTIES", 
    "HISTORICAL", 
    "RANKED", 
    "RANKED_10X10", 
    "STATICTEAM", 
    "STATICTEAM_SEASON", 
    "TEAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ProfileStatistics__rankedController", 
    "_ProfileStatistics__updateStaticDropdownData", 
    "_dispose", 
    "_getNecessaryStats", 
    "_populate", 
    "_receiveFortDossier", 
    "_sendAccountData", 
    "_setInitData", 
    "_setStatisticsVO", 
    "lobbyContext", 
    "onCompletedSeasonsInfoChanged", 
    "requestDossier", 
    "setSeason", 
    "showPlayersStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._ProfileStatistics__updateStaticDropdownData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._getNecessaryStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._receiveFortDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._sendAccountData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._setInitData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._setStatisticsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.onCompletedSeasonsInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.requestDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.setSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.showPlayersStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics"
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.getBattleHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.getComp7SeasonManagers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.getComp7StatisticsVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battlesType, targetData, accountDossier, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics._makeBattleTypesDropDown (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.Comp7ProfileStatistics._setStatisticsVO (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.PROFILE_DROPDOWN_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **INHERITS** -> gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._setInitData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._ProfileStatistics__updateStaticDropdownData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._populate (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._dispose (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.showPlayersStats (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.onCompletedSeasonsInfoChanged (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._sendAccountData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._getNecessaryStats (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.setSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._setStatisticsVO (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics._receiveFortDossier (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics - **DECLARES_METHOD** -> comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_statistics.ProfileStatistics.requestDossier (Runtime class dictionary)