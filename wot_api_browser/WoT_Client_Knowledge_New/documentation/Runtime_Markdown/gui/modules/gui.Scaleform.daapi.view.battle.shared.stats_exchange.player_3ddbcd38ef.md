# gui.Scaleform.daapi.view.battle.shared.stats_exchange.player

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.stats_exchange.player
- **Objects:** 18
- **Updated:** 2026-12-02 11:00:53

## Objects

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/player.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "InvitationStatusComponent", 
    "InvitationsExchangeBlock", 
    "PLAYER_STATUS", 
    "PlayerStatusComponent", 
    "SoftException", 
    "UserTagsItemData", 
    "UsersTagsListExchangeData", 
    "absolute_import", 
    "broker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.INVITATION_DELIVERY_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FORBIDDEN_BY_RECEIVER", 
    "FORBIDDEN_BY_SENDER", 
    "NONE", 
    "RECEIVED_FROM", 
    "RECEIVED_INACTIVE", 
    "SENT_INACTIVE", 
    "SENT_TO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationStatusComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addSortIDs", 
    "addTotalStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock.addSortIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP, *flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock.addTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.PLAYER_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT", 
    "IS_ACTION_DISABLED", 
    "IS_PLAYER_SELECTED", 
    "IS_SQUAD_MAN", 
    "IS_SQUAD_PERSONAL", 
    "IS_TEAM_KILLER", 
    "IS_VOIP_DISABLED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.PlayerStatusComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_avatarSessionID", 
    "_igrType", 
    "_tags", 
    "addUserTags", 
    "addVehicleInfo", 
    "clear", 
    "destroy", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.addUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addSortIDs", 
    "addTotalStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData.addSortIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP, *flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData.addTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.addUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UserTagsItemData.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.PLAYER_STATUS - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationStatusComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.UsersTagsListExchangeData.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.InvitationsExchangeBlock.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.INVITATION_DELIVERY_STATUS - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.PlayerStatusComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.StatusComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.player.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)