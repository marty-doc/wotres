# gui.battle_control.arena_info.arena_descrs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.arena_info.arena_descrs
- **Objects:** 186
- **Updated:** 2026-12-02 11:03:53

## Objects

### gui.battle_control.arena_info.arena_descrs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/arena_info/arena_descrs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ArenaDescriptionWithInvitation", 
    "ArenaWithBasesDescription", 
    "ArenaWithL10nDescription", 
    "ArenaWithLabelDescription", 
    "BattleReplay", 
    "BattleRoyaleDescription", 
    "DefaultArenaGuiDescription", 
    "EpicBattlesDescription", 
    "FLBattleTypeDescription", 
    "IArenaGuiDescription", 
    "ILobbyContext", 
    "IS_DEVELOPMENT", 
    "MENU", 
    "R", 
    "WinStatus", 
    "_getDefaultTeamName", 
    "absolute_import", 
    "backport", 
    "collectArenaDescrs", 
    "createDescription", 
    "dependency", 
    "functions", 
    "getNecessaryArenaFrameName", 
    "getPrebattleFullDescription", 
    "guiType", 
    "i18n", 
    "registerArenaDescrs", 
    "settings", 
    "toUpper", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isInvitationEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDescriptionString", 
    "getFrameLabel", 
    "getLegacyFrameLabel", 
    "isInvitationEnabled", 
    "isQuestEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getDescriptionString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getLegacyFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.isInvitationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.isQuestEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_decorated", 
    "_l10nDescription", 
    "clear", 
    "getArenaBonusType", 
    "getBattleTypeIconPath", 
    "getDescriptionString", 
    "getFrameLabel", 
    "getGuiEventType", 
    "getLegacyFrameLabel", 
    "getReservesModifier", 
    "getScreenIcon", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSmallIcon", 
    "getTeamName", 
    "getTeamWinStatus", 
    "getTypeName", 
    "getWinString", 
    "isBaseExists", 
    "isInvitationEnabled", 
    "isPersonalDataSet", 
    "isQuestEnabled", 
    "setPersonalData"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getBattleTypeIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getDescriptionString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getGuiEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getLegacyFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getReservesModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getScreenIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSelectedQuestIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSelectedQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTeamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTeamWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTypeName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getWinString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isBaseExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isInvitationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isPersonalDataSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isQuestEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.setPersonalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFrameLabel", 
    "getLegacyFrameLabel"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getLegacyFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getScreenIcon", 
    "getWinString"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription.getScreenIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription.getWinString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_getScreenImg", 
    "_isPersonalDataSet", 
    "_questInfo", 
    "_selectedQuestIDs", 
    "_selectedQuestInfo", 
    "_team", 
    "_visitor", 
    "clear", 
    "getArenaBonusType", 
    "getBattleTypeIconPath", 
    "getDescriptionString", 
    "getFrameLabel", 
    "getGuiEventType", 
    "getLegacyFrameLabel", 
    "getReservesModifier", 
    "getRespawnIcon", 
    "getScreenIcon", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSmallIcon", 
    "getTeamName", 
    "getTeamWinStatus", 
    "getTypeName", 
    "getWinString", 
    "isBaseExists", 
    "isInvitationEnabled", 
    "isPersonalDataSet", 
    "isQuestEnabled", 
    "setPersonalData"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription._getScreenImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subdir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getBattleTypeIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getDescriptionString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getGuiEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getLegacyFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getReservesModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getRespawnIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getScreenIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSelectedQuestIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSelectedQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTeamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTeamWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTypeName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getWinString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isBaseExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isInvitationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isPersonalDataSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isQuestEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.setPersonalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EpicBattlesDescription__lobbyContext", 
    "getBattleTypeIconPath", 
    "getDescriptionString", 
    "getReservesModifier", 
    "getTeamName", 
    "getWinString"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getBattleTypeIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getDescriptionString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getReservesModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getTeamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getWinString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_FLBattleTypeDescription__getDescription", 
    "_FLBattleTypeDescription__getRI", 
    "_FLBattleTypeDescription__getRS", 
    "getBattleTypeIconPath", 
    "getDescription", 
    "getShortDescription", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (descriptionType, reservesModifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getRI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getRS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getBattleTypeIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=, sizeFolder=c_136x136)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "clear", 
    "getArenaBonusType", 
    "getBattleTypeIconPath", 
    "getDescriptionString", 
    "getFrameLabel", 
    "getGuiEventType", 
    "getLegacyFrameLabel", 
    "getReservesModifier", 
    "getScreenIcon", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSmallIcon", 
    "getTeamName", 
    "getTeamWinStatus", 
    "getTypeName", 
    "getWinString", 
    "isBaseExists", 
    "isInvitationEnabled", 
    "isPersonalDataSet", 
    "isQuestEnabled", 
    "setPersonalData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getBattleTypeIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getDescriptionString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getGuiEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getLegacyFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getReservesModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getScreenIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSelectedQuestIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSelectedQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTeamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTeamWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTypeName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getWinString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isBaseExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isInvitationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isPersonalDataSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isQuestEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.setPersonalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.arena_info.arena_descrs.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_control.arena_info.arena_descrs.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_descrs.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_descrs.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_descrs.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_control.arena_info.arena_descrs.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.arena_descrs.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.arena_info.arena_descrs.WinStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.WinStatus.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.WinStatus.fromWinnerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, winnerTeam, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.WinStatus.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.WinStatus.isDraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.WinStatus.isLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.WinStatus.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.WinStatus.isWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.arena_descrs.WinStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs._getDefaultTeamName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isAlly)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.collectArenaDescrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.createDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.getNecessaryArenaFrameName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.getPrebattleFullDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extraData=, escapeHtml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.guiType

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.registerArenaDescrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, arenaDescrClass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.arena_descrs.toUpper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTeamName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isQuestEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTeamWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isBaseExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getScreenIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getLegacyFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getWinString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.isPersonalDataSet (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getDescriptionString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.setPersonalData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getGuiEventType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSmallIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSelectedQuestInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getSelectedQuestIDs (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription.getTypeName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getTeamName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getDescriptionString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getWinString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.EpicBattlesDescription.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs.WinStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.WinStatus - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.WinStatus.isWin (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.WinStatus.isDraw (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.WinStatus.isValid (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.WinStatus.getStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.WinStatus.fromWinnerTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.WinStatus.isLose (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.WinStatus - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.WinStatus.empty (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTeamName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription._getScreenImg (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isPersonalDataSet (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isBaseExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getScreenIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getLegacyFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isQuestEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getWinString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTeamWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getDescriptionString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getRespawnIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.setPersonalData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getGuiEventType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSmallIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSelectedQuestInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getSelectedQuestIDs (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription.getTypeName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.IArenaGuiDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTeamName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isQuestEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTeamWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isBaseExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getScreenIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getLegacyFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getWinString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.isPersonalDataSet (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getDescriptionString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.setPersonalData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getGuiEventType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSmallIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSelectedQuestInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getSelectedQuestIDs (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithL10nDescription.getTypeName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription.getWinString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.BattleRoyaleDescription.getScreenIcon (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs - **IMPORTS** -> gui.shared.utils.functions (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs - **IMPORTS** -> gui.battle_control.arena_info.settings (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getLegacyFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription.getFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.header_level (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.browser_customtitle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.nations (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.tank_params (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.datetime_months_full (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.contextmenu (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.tankmen (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.internetProviderTariff (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.denunciation (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.datetime_months (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.classesShort (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.loading_battletypes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.internetProviderName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.levels_roman (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.levels (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.datetime_months_short (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.header_vehicletype (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.MENU - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getLegacyFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.isQuestEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getFrameLabel (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.getDescriptionString (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaWithBasesDescription.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getShortDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getRI (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getTitle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.FLBattleTypeDescription._FLBattleTypeDescription__getRS (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.arena_info.arena_descrs.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.arena_info.arena_descrs.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)