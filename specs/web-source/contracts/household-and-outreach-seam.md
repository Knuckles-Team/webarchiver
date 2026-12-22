# Contract — shared vocabulary, roles and write rules

Provider: medulla MEDULLA-BUSINESS-OPS-R007.2
Provider: medulla MEDULLA-BUSINESS-OPS-R010.1
Provider: scion-sdk SCION-CONNECTOR-CONTROL-R995.2
Consumer: webarchiver CONN-WEBARCHIVER-WEB-SOURCE-R020.1
Consumer: webarchiver CONN-WEBARCHIVER-WEB-SOURCE-R020.2

## Wire shape

The connector maps its records to the engine classes named in the rows, states its system role on its data location and names the concept of each write tool through `operatesOn`. Values cross as tool results and pack records. The connector calls no other connector.

## Refusal codes

The connector passes the refusals of its upstream through the SDK. The engine and the host own `WRITE_TARGET_*`, `WRITE_NOT_AUTHORITY` and `MIRROR_WRITE_INVALID`.

## Authoritative types

The core ontology of the engine for the classes, and `DataLocation` and the sensitive result mark of the connector SDK.

## Test vectors

The planned tests named in requirements.md use recorded upstream answers with invented values.
