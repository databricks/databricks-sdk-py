# Code generated from OpenAPI specs by Databricks SDK Generator. DO NOT EDIT.
# ruff: noqa: F811, F841
# F401 is intentionally NOT covered: `make fmt` uses `ruff check --fix-only`
# to strip the fat-import header below; ignoring F401 would defeat that.

from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Any, Iterator, Optional

from google.protobuf.timestamp_pb2 import Timestamp

import logging

from databricks.sdk.service._internal import (
    _enum,
    _from_dict,
    _int64,
    _repeated_dict,
    _repeated_int64,
    _timestamp,
)


_LOG = logging.getLogger("databricks.sdk")


# all definitions in this file are in alphabetical order


@dataclass
class AiClassifyOptions:
    """ai_classify"""

    enable_confidence_scores: Optional[bool] = None
    """When true, includes a per-label confidence score in the response."""

    enable_rationales: Optional[bool] = None
    """When true, includes a rationale explaining each classification in the response."""

    instructions: Optional[str] = None
    """Natural-language guidance that steers how the text is classified (up to 20,000 characters)."""

    multilabel: Optional[bool] = None
    """When true, allows more than one label to be returned per input."""

    version: Optional[str] = None
    """The function version to invoke. Defaults to the latest version. Supported versions: ["2.1"]."""

    def as_dict(self) -> dict:
        """Serializes the AiClassifyOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.enable_confidence_scores is not None:
            body["enable_confidence_scores"] = self.enable_confidence_scores
        if self.enable_rationales is not None:
            body["enable_rationales"] = self.enable_rationales
        if self.instructions is not None:
            body["instructions"] = self.instructions
        if self.multilabel is not None:
            body["multilabel"] = self.multilabel
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiClassifyOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.enable_confidence_scores is not None:
            body["enable_confidence_scores"] = self.enable_confidence_scores
        if self.enable_rationales is not None:
            body["enable_rationales"] = self.enable_rationales
        if self.instructions is not None:
            body["instructions"] = self.instructions
        if self.multilabel is not None:
            body["multilabel"] = self.multilabel
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiClassifyOptions:
        """Deserializes the AiClassifyOptions from a dictionary."""
        return cls(
            enable_confidence_scores=d.get("enable_confidence_scores", None),
            enable_rationales=d.get("enable_rationales", None),
            instructions=d.get("instructions", None),
            multilabel=d.get("multilabel", None),
            version=d.get("version", None),
        )


@dataclass
class AiClassifyResponse:
    metadata: Optional[AiClassifyResponseMetadata] = None
    """Additional metadata returned by AI Classify."""

    response: Optional[any] = None
    """The function result as a JSON value. An array of per-label objects: one element in single-label
    mode (the default), or multiple elements when ``multilabel`` is true. When
    ``enable_confidence_scores`` and ``enable_rationales`` are true, ``confidence_score`` and
    ``rationale`` are included in each response value, respectively."""

    def as_dict(self) -> dict:
        """Serializes the AiClassifyResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metadata:
            body["metadata"] = self.metadata.as_dict()
        if self.response:
            body["response"] = self.response
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiClassifyResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metadata:
            body["metadata"] = self.metadata
        if self.response:
            body["response"] = self.response
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiClassifyResponse:
        """Deserializes the AiClassifyResponse from a dictionary."""
        return cls(metadata=_from_dict(d, "metadata", AiClassifyResponseMetadata), response=d.get("response", None))


@dataclass
class AiClassifyResponseMetadata:
    version: Optional[str] = None
    """The resolved function version."""

    def as_dict(self) -> dict:
        """Serializes the AiClassifyResponseMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiClassifyResponseMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiClassifyResponseMetadata:
        """Deserializes the AiClassifyResponseMetadata from a dictionary."""
        return cls(version=d.get("version", None))


@dataclass
class AiDecideOptions:
    """ai_decide"""

    version: Optional[str] = None
    """Set to ``"2.0"``. If unset, the deprecated version 1.0 is used during the [migration
    period](/api/ai-functions/v1#aidecide)."""

    def as_dict(self) -> dict:
        """Serializes the AiDecideOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiDecideOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiDecideOptions:
        """Deserializes the AiDecideOptions from a dictionary."""
        return cls(version=d.get("version", None))


@dataclass
class AiDecideResponse:
    metadata: Optional[AiDecideResponseMetadata] = None
    """Metadata identifying the function API version used for this request."""

    response: Optional[any] = None
    """A JSON object containing an ``answers`` map with one answer for each question, keyed by the same
    IDs as ``questions``.
    
    Each answer has a ``type`` matching its question and the following fields:
    
    - ``choice``: choice is the highest-probability option from ``criteria``. ``probabilities`` maps
      every option name to its probability. ``confidence`` is a number from 0 to 1 indicating how
      well the state supports the assessment. The ``probabilities`` values sum to 1. For example:
    
    .. code-block:: json
    
       {
       "answers": {
       "team": {
       "type": "choice",
       "choice": "billing",
       "probabilities": {
       "billing": 0.85,
       "technical_support": 0.15
       },
       "confidence": 0.9
       }
       }
       }
    
    - ``noul``: ``probability`` is a number from 0 to 1 estimating the probability that the answer
      is true. For example:
    
    .. code-block:: json
    
       {
       "answers": {
       "escalate": {
       "type": "noul",
       "probability": 0.8
       }
       }
       }
    
    - ``score``: score is a numeric rating on the zero-based scale defined by ``criteria``. It can
      fall between levels, from 0 to the number of levels minus 1. ``probabilities`` maps each level
      index to its probability, and ``legend`` maps each index to its original description. Both
      maps use string keys such as "0", "1", and "2". ``confidence`` is a number from 0 to 1
      indicating how well the state supports the assessment. The ``probabilities`` values sum to 1.
      Depending on the model, ``score`` may be truncated and ``probabilities`` rounded to 2 decimal
      places while preserving a sum of 1, so the score can differ slightly from the
      probability-weighted mean computed from the returned probabilities. For example:
    
    .. code-block:: json
    
       {
       "answers": {
       "urgency": {
       "type": "score",
       "score": 1.6,
       "probabilities": {
       "0": 0.1,
       "1": 0.2,
       "2": 0.7
       },
       "legend": {
       "0": "Routine: can wait a few days",
       "1": "Time-sensitive: needs attention today",
       "2": "Critical: needs immediate action"
       },
       "confidence": 0.85
       }
       }
       }"""

    def as_dict(self) -> dict:
        """Serializes the AiDecideResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metadata:
            body["metadata"] = self.metadata.as_dict()
        if self.response:
            body["response"] = self.response
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiDecideResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metadata:
            body["metadata"] = self.metadata
        if self.response:
            body["response"] = self.response
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiDecideResponse:
        """Deserializes the AiDecideResponse from a dictionary."""
        return cls(metadata=_from_dict(d, "metadata", AiDecideResponseMetadata), response=d.get("response", None))


@dataclass
class AiDecideResponseMetadata:
    version: Optional[str] = None
    """The function API version used to evaluate the request."""

    def as_dict(self) -> dict:
        """Serializes the AiDecideResponseMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiDecideResponseMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiDecideResponseMetadata:
        """Deserializes the AiDecideResponseMetadata from a dictionary."""
        return cls(version=d.get("version", None))


@dataclass
class AiExtractBbox:
    """A bounding box on a source page; used by bbox-input citations."""

    coord: Optional[List[int]] = None
    """Pixel coordinates on the page image as [x0, y0, x1, y1]."""

    page_id: Optional[int] = None
    """0-based page index the box is on."""

    def as_dict(self) -> dict:
        """Serializes the AiExtractBbox into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.coord:
            body["coord"] = [v for v in self.coord]
        if self.page_id is not None:
            body["page_id"] = self.page_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiExtractBbox into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.coord:
            body["coord"] = self.coord
        if self.page_id is not None:
            body["page_id"] = self.page_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiExtractBbox:
        """Deserializes the AiExtractBbox from a dictionary."""
        return cls(coord=_repeated_int64(d, "coord"), page_id=_int64(d, "page_id"))


@dataclass
class AiExtractCitation:
    """A citation locating an extracted value in the source. start/stop are set for span (STRING input)
    citations, bbox for bbox (parsed-document input) citations."""

    bbox: Optional[List[AiExtractBbox]] = None
    """Bounding boxes locating the citation on the source pages; set for bbox citations."""

    id: Optional[int] = None
    """Integer matching a citation_ids entry on an extracted field."""

    start: Optional[int] = None
    """Inclusive 0-based character offset into the input string; set for span citations."""

    stop: Optional[int] = None
    """Exclusive 0-based character offset into the input string; set for span citations."""

    def as_dict(self) -> dict:
        """Serializes the AiExtractCitation into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.bbox:
            body["bbox"] = [v.as_dict() for v in self.bbox]
        if self.id is not None:
            body["id"] = self.id
        if self.start is not None:
            body["start"] = self.start
        if self.stop is not None:
            body["stop"] = self.stop
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiExtractCitation into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.bbox:
            body["bbox"] = self.bbox
        if self.id is not None:
            body["id"] = self.id
        if self.start is not None:
            body["start"] = self.start
        if self.stop is not None:
            body["stop"] = self.stop
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiExtractCitation:
        """Deserializes the AiExtractCitation from a dictionary."""
        return cls(
            bbox=_repeated_dict(d, "bbox", AiExtractBbox),
            id=_int64(d, "id"),
            start=_int64(d, "start"),
            stop=_int64(d, "stop"),
        )


@dataclass
class AiExtractOptions:
    """ai_extract"""

    enable_citations: Optional[bool] = None
    """When true, includes citation metadata locating each extracted value in the source. Depending on
    the type of input, citations can be one of two types:
    
    For raw text (STRING) inputs, a citation is a span of text in the original input. Each object in
    ``metadata.citations`` has an ``id`` (integer matching a ``citation_ids`` entry on a field), a
    ``start`` (inclusive 0-based character offset into the input string), and a ``stop`` (exclusive
    0-based character offset into the input string).
    
    For PDF documents and images (when using ai_extract downstream of ai_parse_document), a citation
    is a bounding box in the original input. Each object in ``metadata.citations`` has an ``id``
    (integer matching a ``citation_ids`` entry on a field) and a ``bbox`` (array of {coord, page_id}
    objects, identical in shape to element.bbox in ai_parse_document output; coord is pixel
    coordinates on the page image as [x0, y0, x1, y1], and page_id is a 0-based page index)."""

    enable_confidence_scores: Optional[bool] = None
    """When true, includes a per-field confidence score in the response."""

    instructions: Optional[str] = None
    """Natural-language guidance that steers how data is extracted (up to 20,000 characters)."""

    mode: Optional[str] = None
    """Extraction mode. Supported modes: "precision" — more powerful extraction for complex schemas,
    long documents, and reasoning-heavy extractions. Defaults to none (standard extraction)."""

    version: Optional[str] = None
    """The function version to invoke. Defaults to the latest version. Supported versions: ["2.1"]."""

    def as_dict(self) -> dict:
        """Serializes the AiExtractOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.enable_citations is not None:
            body["enable_citations"] = self.enable_citations
        if self.enable_confidence_scores is not None:
            body["enable_confidence_scores"] = self.enable_confidence_scores
        if self.instructions is not None:
            body["instructions"] = self.instructions
        if self.mode is not None:
            body["mode"] = self.mode
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiExtractOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.enable_citations is not None:
            body["enable_citations"] = self.enable_citations
        if self.enable_confidence_scores is not None:
            body["enable_confidence_scores"] = self.enable_confidence_scores
        if self.instructions is not None:
            body["instructions"] = self.instructions
        if self.mode is not None:
            body["mode"] = self.mode
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiExtractOptions:
        """Deserializes the AiExtractOptions from a dictionary."""
        return cls(
            enable_citations=d.get("enable_citations", None),
            enable_confidence_scores=d.get("enable_confidence_scores", None),
            instructions=d.get("instructions", None),
            mode=d.get("mode", None),
            version=d.get("version", None),
        )


@dataclass
class AiExtractResponse:
    metadata: Optional[AiExtractResponseMetadata] = None
    """Additional metadata returned by AI Extract."""

    response: Optional[any] = None
    """The function result as a JSON value. When ``enable_confidence_scores`` and ``enable_citations``
    are true, ``confidence`` and ``citation_ids`` are included in each response field, respectively."""

    def as_dict(self) -> dict:
        """Serializes the AiExtractResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.metadata:
            body["metadata"] = self.metadata.as_dict()
        if self.response:
            body["response"] = self.response
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiExtractResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.metadata:
            body["metadata"] = self.metadata
        if self.response:
            body["response"] = self.response
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiExtractResponse:
        """Deserializes the AiExtractResponse from a dictionary."""
        return cls(metadata=_from_dict(d, "metadata", AiExtractResponseMetadata), response=d.get("response", None))


@dataclass
class AiExtractResponseMetadata:
    chunk_type: Optional[str] = None
    """How the source was chunked for citation offsets (span for text input, bbox for parsed-document
    input); present when citations are enabled."""

    citations: Optional[List[AiExtractCitation]] = None
    """Citation objects locating each result in the source; present when citations are enabled."""

    mode: Optional[str] = None
    """The resolved extraction mode; present when a non-default mode was used."""

    version: Optional[str] = None
    """The resolved function version."""

    def as_dict(self) -> dict:
        """Serializes the AiExtractResponseMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.chunk_type is not None:
            body["chunk_type"] = self.chunk_type
        if self.citations:
            body["citations"] = [v.as_dict() for v in self.citations]
        if self.mode is not None:
            body["mode"] = self.mode
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiExtractResponseMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.chunk_type is not None:
            body["chunk_type"] = self.chunk_type
        if self.citations:
            body["citations"] = self.citations
        if self.mode is not None:
            body["mode"] = self.mode
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiExtractResponseMetadata:
        """Deserializes the AiExtractResponseMetadata from a dictionary."""
        return cls(
            chunk_type=d.get("chunk_type", None),
            citations=_repeated_dict(d, "citations", AiExtractCitation),
            mode=d.get("mode", None),
            version=d.get("version", None),
        )


@dataclass
class AiParseDocumentFileMetadata:
    """Metadata about the source file; present only for file-path input."""

    file_modification_time: Optional[str] = None
    """Last-modified timestamp of the source file, as an HTTP date string."""

    file_name: Optional[str] = None
    """Base name of the source file."""

    file_path: Optional[str] = None
    """Unity Catalog volume path of the source file."""

    file_size: Optional[int] = None
    """Size of the source file in bytes."""

    def as_dict(self) -> dict:
        """Serializes the AiParseDocumentFileMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.file_modification_time is not None:
            body["file_modification_time"] = self.file_modification_time
        if self.file_name is not None:
            body["file_name"] = self.file_name
        if self.file_path is not None:
            body["file_path"] = self.file_path
        if self.file_size is not None:
            body["file_size"] = self.file_size
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiParseDocumentFileMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.file_modification_time is not None:
            body["file_modification_time"] = self.file_modification_time
        if self.file_name is not None:
            body["file_name"] = self.file_name
        if self.file_path is not None:
            body["file_path"] = self.file_path
        if self.file_size is not None:
            body["file_size"] = self.file_size
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiParseDocumentFileMetadata:
        """Deserializes the AiParseDocumentFileMetadata from a dictionary."""
        return cls(
            file_modification_time=d.get("file_modification_time", None),
            file_name=d.get("file_name", None),
            file_path=d.get("file_path", None),
            file_size=_int64(d, "file_size"),
        )


@dataclass
class AiParseDocumentOptions:
    """ai_parse_document"""

    description_element_types: Optional[str] = None
    """Element types for which an AI-generated description is produced. Use "*" (default) to generate
    descriptions for all supported element types, "figure" to generate them for figures only, or ""
    (empty string) to generate none. Only figure descriptions are supported for version "2.0", so
    "*" and "figure" produce the same behavior."""

    image_output_path: Optional[str] = None
    """Unity Catalog volume path where rendered page and element images are written."""

    page_range: Optional[str] = None
    """Pages to parse (1-indexed), as a comma-separated list of page numbers or ranges (e.g.
    "1,3,5-10")."""

    version: Optional[str] = None
    """The ai_parse_document output schema version. Supported value: "2.0"."""

    def as_dict(self) -> dict:
        """Serializes the AiParseDocumentOptions into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.description_element_types is not None:
            body["description_element_types"] = self.description_element_types
        if self.image_output_path is not None:
            body["image_output_path"] = self.image_output_path
        if self.page_range is not None:
            body["page_range"] = self.page_range
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiParseDocumentOptions into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.description_element_types is not None:
            body["description_element_types"] = self.description_element_types
        if self.image_output_path is not None:
            body["image_output_path"] = self.image_output_path
        if self.page_range is not None:
            body["page_range"] = self.page_range
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiParseDocumentOptions:
        """Deserializes the AiParseDocumentOptions from a dictionary."""
        return cls(
            description_element_types=d.get("description_element_types", None),
            image_output_path=d.get("image_output_path", None),
            page_range=d.get("page_range", None),
            version=d.get("version", None),
        )


@dataclass
class AiParseDocumentPageError:
    """A single page that failed to parse while the overall request succeeded."""

    error_message: Optional[str] = None
    """Message describing why the page failed."""

    page_id: Optional[int] = None
    """0-based index of the page that failed."""

    def as_dict(self) -> dict:
        """Serializes the AiParseDocumentPageError into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.error_message is not None:
            body["error_message"] = self.error_message
        if self.page_id is not None:
            body["page_id"] = self.page_id
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiParseDocumentPageError into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.error_message is not None:
            body["error_message"] = self.error_message
        if self.page_id is not None:
            body["page_id"] = self.page_id
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiParseDocumentPageError:
        """Deserializes the AiParseDocumentPageError from a dictionary."""
        return cls(error_message=d.get("error_message", None), page_id=_int64(d, "page_id"))


@dataclass
class AiParseDocumentResponse:
    document: Optional[any] = None
    """The parsed document as a JSON value, containing the extracted pages and elements."""

    error_status: Optional[List[AiParseDocumentPageError]] = None
    """Per-page partial-failure details; present when the request succeeds (2xx) but individual pages
    fail."""

    metadata: Optional[AiParseDocumentResponseMetadata] = None
    """Additional metadata returned by AI Parse Document."""

    def as_dict(self) -> dict:
        """Serializes the AiParseDocumentResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.document:
            body["document"] = self.document
        if self.error_status:
            body["error_status"] = [v.as_dict() for v in self.error_status]
        if self.metadata:
            body["metadata"] = self.metadata.as_dict()
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiParseDocumentResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.document:
            body["document"] = self.document
        if self.error_status:
            body["error_status"] = self.error_status
        if self.metadata:
            body["metadata"] = self.metadata
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiParseDocumentResponse:
        """Deserializes the AiParseDocumentResponse from a dictionary."""
        return cls(
            document=d.get("document", None),
            error_status=_repeated_dict(d, "error_status", AiParseDocumentPageError),
            metadata=_from_dict(d, "metadata", AiParseDocumentResponseMetadata),
        )


@dataclass
class AiParseDocumentResponseMetadata:
    file_metadata: Optional[AiParseDocumentFileMetadata] = None
    """Describes the source file; present only for file-path input."""

    id: Optional[str] = None
    """Unique identifier for the parse request."""

    version: Optional[str] = None
    """The resolved function version."""

    def as_dict(self) -> dict:
        """Serializes the AiParseDocumentResponseMetadata into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.file_metadata:
            body["file_metadata"] = self.file_metadata.as_dict()
        if self.id is not None:
            body["id"] = self.id
        if self.version is not None:
            body["version"] = self.version
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the AiParseDocumentResponseMetadata into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.file_metadata:
            body["file_metadata"] = self.file_metadata
        if self.id is not None:
            body["id"] = self.id
        if self.version is not None:
            body["version"] = self.version
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> AiParseDocumentResponseMetadata:
        """Deserializes the AiParseDocumentResponseMetadata from a dictionary."""
        return cls(
            file_metadata=_from_dict(d, "file_metadata", AiParseDocumentFileMetadata),
            id=d.get("id", None),
            version=d.get("version", None),
        )


@dataclass
class Batch:
    """The AI Functions Asynchronous API lets you process large volumes of requests as a batch in a
    single call.

    For examples, see
    [``ai_parse_document``](/agents/agent-bricks/document-parsing#asynchronous-api),
    [``ai_extract``](/agents/agent-bricks/info-extraction#asynchronous-api), and
    [``ai_classify``](/agents/agent-bricks/classification#asynchronous-api)."""

    endpoint: str
    """The AI function: ``ai_classify``, ``ai_decide``, ``ai_extract``, or ``ai_parse_document``."""

    input_ref: str
    """Unity Catalog volume path of the JSONL input file (or a volume directory for
    ``ai_parse_document``). Each line is one request in the form ``{"custom_id": ..., "body":
    ...}``, up to 50,000 requests and 200 MiB.
    
    ``body`` holds per-request arguments under their SQL parameter names (see ``params``). Inline
    binary and base64 media inputs are not supported; pass Unity Catalog volume paths for multimodal
    media (for example, documents for ``ai_parse_document`` and image files for ``ai_decide``).
    
    For example, a line for ``ai_classify`` with per-row ``labels``:
    
    .. code-block:: json
    
       {"custom_id": "ticket-1", "body": {"content": "The mug arrived damaged.", "labels": ["refund", "support"]}}
    
    For example, a line for ``ai_decide`` with an image in a volume:
    
    .. code-block:: json
    
       {"custom_id": "ticket-1", "body": {"state": [{"type": "text", "text": "The mug arrived damaged."}, {"type": "image", "file": "/Volumes/main/default/batch/ticket-1.png"}]}}"""

    output_ref: str
    """Unity Catalog volume path to write the JSONL output file to. If the path is a directory, the
    file is ``<path>/<name>_output.jsonl``. Each line is the result of one request, in the form
    ``{"custom_id": ..., "response": ...}``, or ``{"custom_id": ..., "error": {"type": ...,
    "message": ...}}`` for a request that failed or did not finish."""

    create_time: Optional[Timestamp] = None
    """Output only. The time when the batch was created."""

    name: Optional[str] = None
    """Output only. Unique identifier of the batch, returned by create. Format: ``batch_<id>``."""

    params: Optional[Dict[str, any]] = None
    """Parameters applied to every request in the batch, using each function's SQL parameter names. Put
    function options, such as ``version``, in a nested ``options`` object.
    
    Argument placement follows each function's SQL signature:
    
    - **Constant literal parameters in SQL** (for example, ``schema``, ``questions``, or
      ``options``): go in ``params`` only.
    - **SQL expression parameters** (for example, ``content``, ``state``, or ``labels``): go in
      every request's ``body``. Non-input expression parameters (such as ``labels``) can
      alternatively go in ``params`` to share one value across the batch, never in both.
    
    For each function's parameters, see the SQL docs at [AI
    Functions](/large-language-models/ai-functions)."""

    percent_complete: Optional[float] = None
    """Output only. The percentage of requests that are processed, from 0 to 100. Returned when you get
    a batch, not when you list batches."""

    request_counts: Optional[BatchRequestCounts] = None
    """Output only. The number of requests in the batch, by result. Returned when you get a batch, not
    when you list batches."""

    status: Optional[BatchStatus] = None
    """Output only. The status of the batch. A batch starts as ``PENDING``, runs as ``IN_PROGRESS``
    until the output file is written, and ends as ``COMPLETED``. A running batch that is cancelled
    is ``CANCELLING``, then ``CANCELLED``. A ``COMPLETED`` batch can include requests that failed,
    and a ``FAILED`` batch has no ``output_ref``."""

    def as_dict(self) -> dict:
        """Serializes the Batch into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time.ToJsonString()
        if self.endpoint is not None:
            body["endpoint"] = self.endpoint
        if self.input_ref is not None:
            body["input_ref"] = self.input_ref
        if self.name is not None:
            body["name"] = self.name
        if self.output_ref is not None:
            body["output_ref"] = self.output_ref
        if self.params:
            body["params"] = self.params
        if self.percent_complete is not None:
            body["percent_complete"] = self.percent_complete
        if self.request_counts:
            body["request_counts"] = self.request_counts.as_dict()
        if self.status is not None:
            body["status"] = self.status.value
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the Batch into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.create_time is not None:
            body["create_time"] = self.create_time
        if self.endpoint is not None:
            body["endpoint"] = self.endpoint
        if self.input_ref is not None:
            body["input_ref"] = self.input_ref
        if self.name is not None:
            body["name"] = self.name
        if self.output_ref is not None:
            body["output_ref"] = self.output_ref
        if self.params:
            body["params"] = self.params
        if self.percent_complete is not None:
            body["percent_complete"] = self.percent_complete
        if self.request_counts:
            body["request_counts"] = self.request_counts
        if self.status is not None:
            body["status"] = self.status
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> Batch:
        """Deserializes the Batch from a dictionary."""
        return cls(
            create_time=_timestamp(d, "create_time"),
            endpoint=d.get("endpoint", None),
            input_ref=d.get("input_ref", None),
            name=d.get("name", None),
            output_ref=d.get("output_ref", None),
            params=d.get("params", None),
            percent_complete=d.get("percent_complete", None),
            request_counts=_from_dict(d, "request_counts", BatchRequestCounts),
            status=_enum(d, "status", BatchStatus),
        )


@dataclass
class BatchRequestCounts:
    """Counts of the requests in a batch."""

    failed: Optional[int] = None
    """Output only. The number of requests that failed. The service does not retry them."""

    succeeded: Optional[int] = None
    """Output only. The number of requests that were processed successfully."""

    total: Optional[int] = None
    """Output only. The number of requests in the batch."""

    def as_dict(self) -> dict:
        """Serializes the BatchRequestCounts into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.failed is not None:
            body["failed"] = self.failed
        if self.succeeded is not None:
            body["succeeded"] = self.succeeded
        if self.total is not None:
            body["total"] = self.total
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the BatchRequestCounts into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.failed is not None:
            body["failed"] = self.failed
        if self.succeeded is not None:
            body["succeeded"] = self.succeeded
        if self.total is not None:
            body["total"] = self.total
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> BatchRequestCounts:
        """Deserializes the BatchRequestCounts from a dictionary."""
        return cls(failed=_int64(d, "failed"), succeeded=_int64(d, "succeeded"), total=_int64(d, "total"))


class BatchStatus(Enum):
    """The status of a batch."""

    CANCELLED = "CANCELLED"
    CANCELLING = "CANCELLING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"
    PENDING = "PENDING"


@dataclass
class CancelBatchResponse:
    def as_dict(self) -> dict:
        """Serializes the CancelBatchResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the CancelBatchResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> CancelBatchResponse:
        """Deserializes the CancelBatchResponse from a dictionary."""
        return cls()


@dataclass
class ListBatchesResponse:
    batches: Optional[List[Batch]] = None
    """The batches in this page."""

    next_page_token: Optional[str] = None
    """A token to get the next page. It is empty on the last page."""

    def as_dict(self) -> dict:
        """Serializes the ListBatchesResponse into a dictionary suitable for use as a JSON request body."""
        body = {}
        if self.batches:
            body["batches"] = [v.as_dict() for v in self.batches]
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    def as_shallow_dict(self) -> dict:
        """Serializes the ListBatchesResponse into a shallow dictionary of its immediate attributes."""
        body = {}
        if self.batches:
            body["batches"] = self.batches
        if self.next_page_token is not None:
            body["next_page_token"] = self.next_page_token
        return body

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> ListBatchesResponse:
        """Deserializes the ListBatchesResponse from a dictionary."""
        return cls(batches=_repeated_dict(d, "batches", Batch), next_page_token=d.get("next_page_token", None))


class AiFunctionsAPI:
    """Transform and enrich data with AI."""

    def __init__(self, api_client):
        self._api = api_client

    def ai_classify(
        self, content: any, labels: any, *, options: Optional[AiClassifyOptions] = None
    ) -> AiClassifyResponse:
        """Classifies content according to a set of provided labels. The AI Classify REST API has a default rate
        limit of 1,200 requests per minute per workspace. Contact your account team to request a higher limit.

        :param content: any
          The content to classify. It accepts a plain string or the response object of
          [ai_parse_document](:method:AiFunctions/AiParseDocument).
        :param labels: any
          The label set to classify as. Either a JSON array of label strings (e.g. ["spam", "not_spam"]), or a
          JSON object mapping each label to a description (e.g. {"spam": "unsolicited bulk message",
          "not_spam": "a legitimate message"}). Accepts 2 to 5000 labels, each 1 to 100 characters. When
          multilabel is true, a single label is also accepted.
        :param options: :class:`AiClassifyOptions` (optional)
          Function options. Omitted fields fall back to their documented defaults.

        :returns: :class:`AiClassifyResponse`
        """

        body = {}
        if content is not None:
            body["content"] = content
        if labels is not None:
            body["labels"] = labels
        if options is not None:
            body["options"] = options.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/ai-functions/ai-classify", body=body, headers=headers)
        return AiClassifyResponse.from_dict(res)

    def ai_decide(self, state: any, questions: any, *, options: Optional[AiDecideOptions] = None) -> AiDecideResponse:
        """Turn text and structured data into decisions your application can use. Define questions and criteria
        to choose an option, estimate a probability, or assign a score given a provided state. The AI Decide
        REST API has a default rate limit of 1,200 requests per minute per workspace. Contact your account
        team to request a higher limit.

        .. note::

           **Note:** The v1 AI Decide syntax supporting strings and objects in ``state`` and objects and
           arrays in ``instructions`` will no longer be supported starting February 1, 2027. To use AI Decide,
           you must set ``options.version`` to ``"2.0"``, pass an array of typed content objects to ``state``,
           and a nonblank string to ``instructions``.

        :param state: any
          A nonempty array of typed content objects shared by all questions. Set ``options.version`` to
          ``"2.0"`` to use this format. Each content object accepts only ``type`` and the content field listed
          below; other fields are rejected. Text and JSON content plus questions must fit within 32 KiB as
          compact UTF-8 JSON, excluding image parts.

          | type | Content field | Value | | --- | --- | --- | | ``text`` | ``text`` | A nonblank string. | |
          ``json`` | ``data`` | A JSON object or array. | | ``image`` | ``image_url`` | An inline base64 PNG
          or JPEG data URL: ``data:image/png;base64,<base64-encoded image bytes>`` or
          ``data:image/jpeg;base64,<base64-encoded image bytes>``. HTTP URLs and file paths are not supported.
          Each image must be at most 4 MiB after base64 decoding, with a resolution up to 1,568 × 1,568
          pixels (or an equivalent pixel count). A request supports up to five images. Images are only
          supported in `select regions
          <https://docs.databricks.com/aws/en/resources/feature-region-support#ai-function-availability>`__. |
        :param questions: any
          A JSON object mapping up to 256 question IDs to their definitions. Each ID must be nonblank; its
          answer is returned with the same ID in ``response.answers``.

          Each definition is an object with the required fields ``type`` and ``instructions``. The
          ``criteria`` field is optional for the type ``noul`` but is required for the types ``choice`` and
          ``score``.

          In AI Decide v2, ``instructions`` and each criteria description must be nonblank strings. Each
          question may contain at most 20,000 characters across its ID, instructions, and criteria.

          The ``type`` can be one of:

          - ``choice``: Selects one option from a defined set. Requires ``criteria`` to be an object mapping 1
            to 255 nonblank option names to nonblank string descriptions. For example:

          .. code-block:: json

             {
             "team": {
             "type": "choice",
             "instructions": "Which team should handle this ticket?",
             "criteria": {
             "billing": "Payments, charges, and refunds",
             "technical_support": "Product errors and troubleshooting"
             }
             }
             }

          - ``noul``: Estimates the probability that the answer to a true-or-false question is true.
            ``criteria`` can take the fields ``true`` or ``false``, or both, with nonblank string
            descriptions. Omit ``criteria`` to use the question alone. For example, both of the following are
            valid:

          .. code-block:: json

             {
             "escalate": {
             "type": "noul",
             "instructions": "Does this ticket need escalation?",
             "criteria": {
             "true": "Suspected fraud or an exception to standard policy",
             "false": "A routine issue frontline support can resolve"
             }
             }
             }

          or

          .. code-block:: json

             {
             "escalate": {
             "type": "noul",
             "instructions": "Does this ticket need escalation?"
             }
             }

          - ``score``: Rates the state on an ordered scale. Requires ``criteria`` to be an array of 2 to 10
            unique, nonblank string descriptions, ordered from low to high. Array positions define levels
            starting at 0. For example:

          .. code-block:: json

             {
             "urgency": {
             "type": "score",
             "instructions": "How urgent is this ticket?",
             "criteria": [
             "Routine: can wait a few days",
             "Time-sensitive: needs attention today",
             "Critical: needs immediate action"
             ]
             }
             }
        :param options: :class:`AiDecideOptions` (optional)
          Function options. Omitted fields fall back to their documented defaults.

        :returns: :class:`AiDecideResponse`
        """

        body = {}
        if options is not None:
            body["options"] = options.as_dict()
        if questions is not None:
            body["questions"] = questions
        if state is not None:
            body["state"] = state
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/ai-functions/ai-decide", body=body, headers=headers)
        return AiDecideResponse.from_dict(res)

    def ai_extract(self, content: any, schema: any, *, options: Optional[AiExtractOptions] = None) -> AiExtractResponse:
        """Extracts structured data from text and documents according to a provided schema. The AI Extract REST
        API has a default rate limit of 120 requests per minute per workspace. Contact your account team to
        request a higher limit.

        :param content: any
          The text to extract from. It accepts a plain string or the response object of
          [ai_parse_document](:method:AiFunctions/AiParseDocument).
        :param schema: any
          The extraction schema defining the fields to extract. Either a JSON array of field names, assumed to
          be strings (e.g. ["company", "valuation"]), or a JSON object mapping each field to its
          type/description (e.g. {"company": {"type": "string", "description": "the company name"}}). Enum
          fields list their values in "labels" (e.g. {"currency": {"type": "enum", "labels": ["USD",
          "EUR"]}}). Primitive and enum fields are nullable by default. Accepts up to 256 fields, 12 levels of
          nesting, and 500 enum values. Supported field types are string, integer, number, boolean, enum,
          object (fields in "properties"), and array (element schema in "items").
        :param options: :class:`AiExtractOptions` (optional)
          Function options. Omitted fields fall back to their documented defaults.

        :returns: :class:`AiExtractResponse`
        """

        body = {}
        if content is not None:
            body["content"] = content
        if options is not None:
            body["options"] = options.as_dict()
        if schema is not None:
            body["schema"] = schema
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/ai-functions/ai-extract", body=body, headers=headers)
        return AiExtractResponse.from_dict(res)

    def ai_parse_document(
        self, content: str, *, options: Optional[AiParseDocumentOptions] = None
    ) -> AiParseDocumentResponse:
        """Parse structured content from unstructured documents.

        :param content: str
          The document to parse. The REST API accepts a Unity Catalog volume path to the source file or a
          base64 data URL containing the file bytes (for example,
          data:application/pdf;base64,<encoded-file-bytes> or data:image/jpeg;base64,<encoded-file-bytes>).
          Supported formats: PDF, DOCX, DOC, PPTX, PPT, JPG, JPEG, PNG, TIFF. Accepts up to 100 pages and 100
          MB per document.
        :param options: :class:`AiParseDocumentOptions` (optional)
          Function options. Omitted fields fall back to their documented defaults.

        :returns: :class:`AiParseDocumentResponse`
        """

        body = {}
        if content is not None:
            body["content"] = content
        if options is not None:
            body["options"] = options.as_dict()
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/ai-functions/ai-parse-document", body=body, headers=headers)
        return AiParseDocumentResponse.from_dict(res)

    def cancel_batch(self, name: str) -> CancelBatchResponse:
        """Starts the asynchronous cancellation of a batch. Requests in progress are stopped, and the results of
        the requests that finished are kept. Cancellation is best effort, so the batch can still complete.

        :param name: str
          Unique identifier of the batch. Format: ``batch_<id>``.

        :returns: :class:`CancelBatchResponse`
        """

        body = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", f"/api/2.0/ai-functions/batches/{name}/cancel", body=body, headers=headers)
        return CancelBatchResponse.from_dict(res)

    def create_batch(self, batch: Batch) -> Batch:
        """Creates a batch that runs an AI function on every request in a JSONL file on a Unity Catalog volume.
        The batch runs asynchronously. To follow its progress, get the batch.

        :param batch: :class:`Batch`
          The batch to create.

        :returns: :class:`Batch`
        """

        body = batch.as_dict()
        query = {}
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("POST", "/api/2.0/ai-functions/batches", body=body, headers=headers)
        return Batch.from_dict(res)

    def get_batch(self, name: str) -> Batch:
        """Gets the latest status and progress of a batch.

        :param name: str
          Unique identifier of the batch. Format: ``batch_<id>``.

        :returns: :class:`Batch`
        """

        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        res = self._api.do("GET", f"/api/2.0/ai-functions/batches/{name}", headers=headers)
        return Batch.from_dict(res)

    def list_batches(self, *, page_size: Optional[int] = None, page_token: Optional[str] = None) -> Iterator[Batch]:
        """Lists the batches that the caller created in this workspace.

        :param page_size: int (optional)
          Maximum number of batches to return in one page.
        :param page_token: str (optional)
          A page token from a previous call to list batches. Omit it to get the first page.

        :returns: Iterator over :class:`Batch`
        """

        query = {}
        if page_size is not None:
            query["page_size"] = page_size
        if page_token is not None:
            query["page_token"] = page_token
        headers = {
            "Accept": "application/json",
        }

        cfg = self._api._cfg
        if cfg.workspace_id:
            headers["X-Databricks-Workspace-Id"] = cfg.workspace_id

        while True:
            json = self._api.do("GET", "/api/2.0/ai-functions/batches", query=query, headers=headers)
            if "batches" in json:
                for v in json["batches"]:
                    yield Batch.from_dict(v)
            if "next_page_token" not in json or not json["next_page_token"]:
                return
            query["page_token"] = json["next_page_token"]
