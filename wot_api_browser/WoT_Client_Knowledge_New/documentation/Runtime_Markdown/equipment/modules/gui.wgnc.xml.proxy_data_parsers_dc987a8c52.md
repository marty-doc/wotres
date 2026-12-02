# gui.wgnc.xml.proxy_data_parsers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.xml.proxy_data_parsers
- **Objects:** 106
- **Updated:** 2026-12-02 11:18:06

## Objects

### gui.wgnc.xml.proxy_data_parsers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/xml/proxy_data_parsers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "ParsersCollection", 
    "PromoDataParser", 
    "ProxyDataItemParser_v2", 
    "SectionParser", 
    "_BecomeRecruiterParser", 
    "_ClanAppAcceptedActionParser", 
    "_ClanAppAcceptedParser", 
    "_ClanAppActionParser", 
    "_ClanAppDeclinedActionParser", 
    "_ClanAppDeclinedParser", 
    "_ClanApplicationParser", 
    "_ClanInviteAcceptedParser", 
    "_ClanInviteActionParser", 
    "_ClanInviteDeclinedParser", 
    "_ClanInviteParser", 
    "_ClanInvitesCreatedParser", 
    "_ClanNotificationParser", 
    "_ClanPersonalAppParser", 
    "_ClanSupplyQuestUpdatedParser", 
    "_IntegratedAuctionBelowCompetitiveRateParser", 
    "_IntegratedAuctionLostRateParser", 
    "_IntegratedAuctionRateErrorParser", 
    "_MapboxEventEndedParser", 
    "_MapboxEventStartedParser", 
    "_MapboxRewardReceivedParser", 
    "_MapboxSurveyAvailableParser", 
    "_PaymentMethodChangeParser", 
    "_PaymentMethodLinkParser", 
    "_PaymentMethodUnlinkParser", 
    "_ProxyDataItemsParser", 
    "_ReferralBubbleParser", 
    "_ShowInBrowserParser", 
    "_ShowPromoParser", 
    "_ShowReferralWindowParser", 
    "_logger", 
    "json", 
    "logging", 
    "parseSize", 
    "proxy_data"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.ParsersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_parsers", 
    "clear", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.ParsersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.ParsersCollection"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.ParsersCollection.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.ParsersCollection"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ALL_FIELDS_MAP", 
    "_BOOL_FIELDS", 
    "_DATA_FIELDS_MAP", 
    "_DATA_FIELD_NAME", 
    "_INT64_FIELDS", 
    "_INT_FIELDS", 
    "_PromoDataParser__abstractParse", 
    "_PromoDataParser__extractFromArray", 
    "_PromoDataParser__extractFromXML", 
    "parse", 
    "parseXML"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__abstractParse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, extractor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__extractFromArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__extractFromXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.PromoDataParser.parseXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.PromoDataParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.ProxyDataItemParser_v2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.SectionParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readString", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.proxy_data_parsers.SectionParser._readString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.proxy_data_parsers.SectionParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.proxy_data_parsers.SectionParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers.SectionParser"
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemClass", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser._getItemClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createItem", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cId, cName, cTag, appId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getItemClass", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser._getItemClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemClass", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser._getItemClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createItem", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cId, cName, cTag, appId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createItem", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account_id, invite_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createItem", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account_id, invite_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createItem", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account_id, invite_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInviteParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInviteParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ClanInvitesCreatedParser__getItems", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser._ClanInvitesCreatedParser__getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createItem", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cId, cName, cTag, appId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser"
}

**Additional Topics:** Clans and Team Play, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface, Missions and Objectives, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Missions and Objectives, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser"
}

**Additional Topics:** Clans and Team Play, User Interface, Missions and Objectives, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser"
}

**Additional Topics:** Events and Handlers, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser"
}

**Additional Topics:** Events and Handlers, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser"
}

**Additional Topics:** Events and Handlers, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser"
}

**Additional Topics:** Events and Handlers, User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser"
}

**Additional Topics:** User Interface, Progression and Economy, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser"
}

**Additional Topics:** User Interface, Progression and Economy, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OPERATION_NAME", 
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_OPERATION_NAME", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_OPERATION_NAME", 
    "getTagName"
  ], 
  "bases": [
    "gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.ParsersCollection"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ShowPromoParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ShowPromoParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowPromoParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ShowPromoParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowPromoParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getTagName", 
    "parse"
  ], 
  "bases": [
    "gui.wgnc.xml.shared_parsers.SectionParser"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser.getTagName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, XML and Game Configuration

### gui.wgnc.xml.proxy_data_parsers.parseSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sizeStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration

## Relationships

- gui.wgnc.xml.proxy_data_parsers.ParsersCollection - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers.ParsersCollection - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers.ParsersCollection.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.ParsersCollection - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers.ParsersCollection.clear (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.ParsersCollection (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanNotificationParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers - **IMPORTS** -> gui.wgnc.proxy_data (Runtime module namespace reference)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser - **INHERITS** -> gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._PaymentMethodLinkParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanApplicationParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionBelowCompetitiveRateParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser - **INHERITS** -> gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser._getItemClass (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedActionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ReferralBubbleParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser._ClanInvitesCreatedParser__getItems (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInvitesCreatedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._BecomeRecruiterParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionLostRateParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ShowReferralWindowParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser - **INHERITS** -> gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInviteAcceptedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowPromoParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ShowPromoParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ShowPromoParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowPromoParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ShowPromoParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.ProxyDataItemParser_v2 - **INHERITS** -> gui.wgnc.xml.proxy_data_parsers._ProxyDataItemsParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ShowInBrowserParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._MapboxSurveyAvailableParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._MapboxEventStartedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanSupplyQuestUpdatedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.SectionParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers.SectionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers.SectionParser._readString (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.SectionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers.SectionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser._getItemClass (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._MapboxRewardReceivedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser - **INHERITS** -> gui.wgnc.xml.proxy_data_parsers._ClanAppActionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser._getItemClass (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedActionParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser - **INHERITS** -> gui.wgnc.xml.proxy_data_parsers._PaymentMethodChangeParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._PaymentMethodUnlinkParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers.PromoDataParser.parseXML (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__abstractParse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers.PromoDataParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__extractFromArray (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers.PromoDataParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers.PromoDataParser._PromoDataParser__extractFromXML (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser - **INHERITS** -> gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanAppAcceptedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers - **IMPORTS** -> json (Runtime module namespace reference)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._MapboxEventEndedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser - **INHERITS** -> gui.wgnc.xml.proxy_data_parsers._ClanPersonalAppParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanAppDeclinedParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._IntegratedAuctionRateErrorParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteParser - **INHERITS** -> gui.wgnc.xml.shared_parsers.SectionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInviteParser.parse (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInviteParser.getTagName (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser - **INHERITS** -> gui.wgnc.xml.proxy_data_parsers._ClanInviteActionParser (Runtime class __bases__)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser._createItem (Runtime class dictionary)
- gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser - **DECLARES_METHOD** -> gui.wgnc.xml.proxy_data_parsers._ClanInviteDeclinedParser.getTagName (Runtime class dictionary)