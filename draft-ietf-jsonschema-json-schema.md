---
title: JSON Schema
docname: draft-ietf-jsonschema-json-schema-latest
category: std
submissiontype: IETF  # also: "independent", "editorial", "IAB", or "IRTF"
area: ART
consensus: true
keyword:
  - Internet-Draft
  - JSON
pi: [toc, sortrefs, symrefs]
v: 3

author:
 -
    name: Lisa Dusseault
    email: lisa@rtfm.com
    organization: Data Transfer Initiative
    role: editor
 -
    ins: A. Wright
    name: Austin Wright
    email: aaa@bzfx.net
 -
    ins: H. Andrews
    name: Henry H. Andrews
    email: henry@henryandrews.net

normative:
  ECMA262:
    author:
      org: European Computer Manufacturers Association
    title: ECMAScript 2026 Language Specification, 17th Edition
    date: 2026-06
    target: https://262.ecma-international.org/17.0/
    seriesinfo:
      ECMA: Standard ECMA-262
  LDP:
    author:
      - ins: S. Speicher
        name: Steve Speicher
        org: IBM Corporation
      - ins: J. Arwe
        name: John Arwe
        org: IBM Corporation
      - ins: A. Malhotra
        name: Ashok Malhotra
        org: Oracle Corporation
    title: Linked Data Platform 1.0
    date: 2015-02-26
    target: http://www.w3.org/TR/2015/REC-ldp-20150226/
    seriesinfo:
      W3C Recommendation: REC-ldp-20150226
  XMLNS:
    author:
      - ins: T. Bray
        name: Tim Bray
        org: Textuality
      - ins: D. Hollander
        name: Dave Hollander
        org: Contivo, Inc.
      - ins: A. Layman
        name: Andrew Layman
        org: Microsoft
      - ins: R. Tobin
        name: Richard Tobin
        org: University of Edinburgh
      - ins: H. Thompson
        name: Henry S. Thompson
        org: University of Edinburgh and W3C
    title: "Namespaces in XML 1.0 (Third Edition)"
    date: 2009-12-08
    target: http://www.w3.org/TR/2009/REC-xml-names-20091208/
    seriesinfo:
      W3C Recommendation: REC-xml-names-20091208

informative:
  ISO8601:
    author:
      org: International Organization for Standardization
    title: "Date and time - Representations for information interchange - Part 1: Basic rules"
    date: 2019-02
    target: https://www.iso.org/standard/70907.html
    seriesinfo:
      ISO: 8601-1:2019

--- abstract

JSON Schema defines the media type "application/schema+json", a JSON-based format
for describing the structure of JSON data.
A JSON Schema may assert constraints on a JSON value,
ways to extract information from it, and how to interact with it.
The "application/schema-instance+json" media type provides additional
feature-rich integration with "application/schema+json" beyond what can be offered
for "application/json" documents.

--- middle

# Introduction


JSON Schemas are documents that describe and constrain JSON values.
JSON Schema defines validation, documentation, hyperlink navigation,
and interaction control of JSON data.

This specification defines JSON Schema core terminology and mechanisms, including
pointing to another JSON Schema by reference,
dereferencing a JSON Schema reference,
specifying the dialect being used,
specifying a dialect's vocabulary requirements,
and defining the expected output.

The status of this document is literally a draft, and it is not ready for implementors
to adopt in place of widely implemented versions of JSON Schema.  It is a proposed
starting point for a WG and a wide consensus process.

## Notational Conventions

{::boilerplate bcp14-tagged}

For brevity, the converse of logical statements is assumed, except for values described as undefined; that is,
"only &lt;X&gt; is accepted" shall imply "&lt;not X&gt; is rejected".

## Audiences

This specification has three reading audiences: authors of JSON Schemas, implementors
of validation or other software, and authors of meta-schemas.

* For schema authors, the chapter on terminology ({{terminology}}) might be the first
read, followed by chapters about
core keywords ({{core-keywords}}),
subschema applicator keywords ({{subschema-keywords}}) and
validation assertion  keywords ({{validation-keywords}})
as these are the keywords most commonly used when authoring schemas. In addition,
the formats used with the `format` keyword are defined in {{format-vocab}}.  Other
sections up to and including {{metadata}} may be interesting depending on
the topic of the chapter.

* Implementors will need to understand the requirements in sections 3 through 10 but also
the requirements on loading and processing schemas ({{loading-and-processing}}),
keyword behaviors ({{keyword-behaviors}}), and formatted output ({{output}}).
Refer to the appendix on keyword dependency implementation ({{impl-deps}}) for additional
guidance on approaches to implementing keyword dependencies.

* Authors of meta-schemas including extensions to JSON Schema will want to read
the chapter on {{meta-schemas}} and {{vocabularies-appendix}}.

## Functionality

A JSON Schema implementation takes input in the form of a JSON-compatible data
structure and performs validation and, if the input is accepted as a valid
instance, returns a standard annotation output.

### Validation

In computer science terms, a JSON Schema document (a _schema_) notates a _grammar_
that describes a _language_ of JSON values.
That is, a schema describes a set of JSON values by listing rules to classify
an _input_ as within or not within the set.
The largest possible set is that of all syntactically valid structured inputs.
The smallest set is the empty set.

A _validator_ (also known as an _acceptor_) is a process that tests if a particular input is described by the schema, by evaluating it against the requirements.
An accepted input is called an _instance_ of the schema, and a rejected input is called a _violation_ of the schema.

### Annotation

A JSON Schema may describe additional output to accompany an "accept" result,
called _annotations_. An annotation is a tuple that, at the minimum, relates a
particular annotation keyword in the schema to a particular value within the
instance. Annotations typically document the meaning of properties, declare
relationships between data, or denote hyperlinks.  Several forms of output are
defined, and the annotation process can be disabled as a performance or
resource consumption optimization.
A basic annotation exampe can be seen at {{title-example}}.

Output annotations might only be "as true as" the input, and useful only for select inputs. For example, annotations may only meaningfully describe inputs with a particular "profile" link relation, or in some particular context. In any event, annotations never describe violations (rejected inputs).

As noted in {{val-ann}}, annotation production and output can be highly
configurable to support performance trade-offs and/or streaming output.

### Internet media types

The specification
registers the "application/schema+json" media type to identify a JSON Schema
resource, and the "application/schema-instance+json" media type to identify
an instance of a particular JSON Schema.

### Keywords

JSON Schema uses *keywords* to assert constraints on JSON values or provide
annotations with additional information.  Additional keywords combine other
keywords or provide references to sub-schemas, features which allow more
complex JSON data structures.

In formal language theory, JSON Schema resembles a context-free language, as
most keywords are context-free.  Thus, JSON instances can be validated quickly
and simply, without I/O or querying data elsewhere in the same JSON instance.

### Vocabularies {#intro-vocabularies}

To facilitate extensibility and re-use, keywords can be organized into
vocabularies. A vocabulary
consists of a list of keywords, together with their syntax and semantics.
A dialect is defined as a set of vocabularies and their required support
identified in a meta-schema.  Vocabularies, dialects and meta-schemas are not
required features for most schema authors to understand, but must be understood
by authors of meta-schemas and handled by implementors of validation or other
JSON Schema processing software.

JSON Schema can be extended either by defining additional vocabularies,
or less formally by defining additional keywords outside of any vocabulary.
Unrecognized individual keywords are handled in accordance with section {{unrecognized}},
while the behavior with respect to an unrecognized vocabulary can be controlled
when declaring which vocabularies are in use.

# Terminology

Terms in this document are consistent with use in other JSON specifications, but
may take on additional nuance in the context of JSON Schema.  These
definitions may provide a useful reference.  More comprehensive
requirements are later in the document.

The terms "JSON", "JSON text", "JSON value", "member", "element", "object", "array",
"number", "string", "boolean", "true", "false", and "null" in this document are to
be interpreted as defined in {{!RFC8259}}.

**JSON Text**

A JSON text is an information resource (series of octets) described by the
application/json media type, as defined in {{RFC8259}}.

**JSON Value**

In addition to {{!RFC8259}}'s definition, {{?RFC9535, Section 1.3}} describes a JSON value
as "*often* constructed by parsing a JSON text" (emphasis added).  Unlike a JSON text,
a JSON value is not required to be a
serialized sequence of octets; it may instead be a parsed, in-memory data
structure.  This document uses *JSON value* when referring to such parsed
or structured data, reserving *JSON text* for the serialized form.

**Input**

A JSON text or JSON value, supplied to a validator
or other implementation, in order to
compare it to a schema, is an input until it is known to be in the valid set
for that schema.

**Instance**

A JSON value that is in the valid set for a given schema is an *instance*
of that schema.

**Schema**

A JSON Schema document, or simply a *schema*, is used to describe
and constrain JSON values.  Used in validation, the schema defines the valid
set, or all possible inputs that validate successfully.
A JSON Schema is also a JSON value and may also be an instance of some meta-schema.

**Output**

A boolean acceptance value and, depending on output configuration,
a data structure reporting errors for rejected input or annotations for
accepted input.  Both errors and annotations use the same set of fields
for expressing how they relate to the input, the schema, and
the validation process.

**Schema Resource**

A JSON *Schema resource* is a schema uniquely identified by a URI, in
contrast to an anonymous schema which has no URI.  A schema is
canonically identified (in the sense of {{?RFC6596}}) by an
absolute URI ({{!RFC3986, Section 4.3}}).

**Keyword**

JSON Schema works by defining keywords with specific behavior.  A *keyword* appears
as a JSON *name* {{!RFC8259}}.  Not all JSON names in a schema are keywords, but
all keywords have required behavior.

Broadly speaking, keywords fall into one or more of five categories:

identifiers
: control schema identification through setting a URI
  for the schema and/or changing how the base URI is determined

assertions
: produce a boolean result info item indicating input acceptance
  or rejection; produce errors upon rejection

annotations
: attach information intended for application use to an instance
  via output

applicators
: apply one or more subschemas to a particular location
  in the instance, and produce a boolean result info item
  that combines or modifies those produced by the subschemas;
  applicators producing an acceptance result suppress the
  errors of any subschemas that produced a rejection

reserved locations
: do not interact with any results or output, but reserve a place
  for a specific purpose to ensure interoperability

Keywords which are properties within the same schema object are referred to as
*adjacent keywords*.

Extension keywords, meaning those defined outside of this document,
are free to define their own behaviors, within the constraints required
by this specification.

**Vocabulary**

A *vocabulary* is a set of keywords that are defined to enable some
functionality, particularly when JSON Schema is extended with external
vocabularies.

**Meta-Schema**

A *meta-schema* describes and constrains schemas which may be instances of the
meta-schema.

**Dialect**

A *dialect* is a set of vocabularies used within a given schema resource,
together with the syntax constraints described by a meta-schema.
The meta-schema's URI also identifies the dialect.

**Root schema**

The root schema is the top-level schema object that serves as the starting point
and container for all of a schema's rules and annotations.  It typically defines
the Base URI for the entire document.

**Subschema**

A subschema is a schema that happens to be located inside another schema.
Structural keywords like 'items' and 'properties' use subschemas to describe
structure inside arrays and objects. Aggregation keywords like 'anyOf' and
'not' direct how to apply the subschemas they hold.

A subschema can be directly inside its parent schema,
can be elsewhere in the Schema Document (using a fragment reference), or
in a separate document (using an absolute reference).

**Implementation**

An implementation is software that implements this specification.  Some
implementations validate inputs, but some implementations generate
documentation, data or code based on a schema.

# Overall Definitions and Requirements {#overall}

This section is the start of normative requirements.

## JSON Schema Documents {#schema-document}

A JSON Schema, with its specific rules or constraints to describe and
validate JSON data, is represented in digital form as a JSON schema document.

A JSON Schema MUST be an *object* or a boolean.
When a schema is an object, it can be seen to be a schema from the '$schema'
keyword in the object.  See below for special treatment of the boolean schemas.


Schemas are used to validate inputs that may be [instances](#input) of the schema,
but each schema can itself
be interpreted as an instance (see [Meta-Schemas](#meta-schemas) for when and
how this happens).

Schema documents SHOULD always be given the media type "application/schema+json",
even when playing the role of an instance.

### Trivial schema documents

The schema values "true" and "false" are trivial schemas. The valid set
for the 'true' schema is all possible syntactically correct inputs, and the valid set
for the 'false' schema is empty.
The trivial boolean schemas exist to clarify schema author intent and
facilitate schema processing optimizations.  They behave identically
to the following schema objects (where "not" is part of the
subschema application vocabulary defined in this document).

true
: Always accepts, equivalent to the empty schema {}

false
: Always rejects, equivalent to the schema { "not": {} }

While the empty schema object is unambiguous, there are many
possible equivalents to the "false" schema.  Using the boolean
values ensures that the intent is clear to both human readers
and implementations.

### Root Schema and Subschemas and Resources {#root}

A JSON Schema resource is a schema which is
canonically identified (in the sense of {{?RFC6596}}) by an
absolute URI ({{!RFC3986, Section 4.3}}).  Schema resources MAY
also be identified by URIs, including URIs with fragments,
if the resulting secondary resource (as defined by
{{!RFC3986, Section 3.5}}) is identical
to the primary resource.  This can occur with the empty fragment,
or when one schema resource is embedded in another.  Any such URIs
with fragments are considered to be non-canonical.

The root schema is always a schema resource, where the
URI is determined as described in {{initial-base}}.

Some keywords take schemas themselves, allowing JSON Schemas to be nested:

~~~~~~~~~~
{::include ./examples/root-and-subschema.json}
~~~~~~~~~~

In this example document, the schema titled "array item" is a subschema,
and the schema titled "root" is the root schema.

As with the root schema, a subschema is either an object or a boolean.

As discussed in {{id-keyword}}, a JSON Schema document
can contain multiple JSON Schema resources.  When used without qualification,
the term "root schema" refers to the document's root schema.  In some
cases, resource root schemas are discussed.  A resource's root schema
is its top-level schema object, which would also be a document root schema
if the resource were to be extracted to a standalone JSON Schema document.

Whether multiple schema resources are embedded or linked with a reference,
they are processed in the same way, with the same available behaviors.

## Input

Any {{RFC8259}}-compliant JSON value or document MAY be used as input.
An instance of a schema is an input that is in the valid set of
that schema.

An input value has one of JSON's six primitive types, and a range of possible
values depending on the type:

null
: A JSON "null" value

boolean
: A JSON "true" or "false" value

object
: An unordered set of properties mapping a string to an instance, the JSON "object" value

array
: An ordered list of instances, with the JSON "array" value

number
: An arbitrary-precision, base-10 decimal number value, from the JSON "number" value

string
: A string of Unicode code points, from the JSON "string" value


Whitespace and formatting concerns, including different lexical
representations of numbers that are equal within the data model, are
outside the scope of JSON Schema.  JSON Schema
[vocabularies](#vocabularies) that wish
to work with such differences in lexical representations SHOULD define
keywords to precisely interpret formatted strings within the data model
rather than relying on having the original JSON representation Unicode
characters available.

Since an object cannot have two properties with the same key, behavior for a
document that tries to define two properties with
the same key in a single object is undefined.

Note that JSON Schema vocabularies are free to define their own extended
type system.  This should not be confused with the core types
defined here.  As an example, "integer" is a reasonable type for a
vocabulary to define as a value for a keyword, but the data model
makes no distinction between integers and other numbers.


### Input Equality {#equal}

Two JSON inputs are said to be equal if and only if they are of the same type
and have the same value according to the JSON data model.
Specifically, this means:

* both are null; or
* both are true; or
* both are false; or
* both are strings, and are the same codepoint-for-codepoint; or
* both are numbers, and have the same mathematical value; or
* both are arrays, and have an equal value item-for-item; or
* both are objects, and each property in one has exactly one property with
  a key equal to the other's, and that other property has an equal
  value.

Implied in this definition is that arrays must be the same length,
objects must have the same number of members,
properties in objects are unordered,
there is no way to define multiple properties with the same key,
and mere formatting differences (indentation, placement of commas, trailing
zeros) are insignificant.
Two equal inputs are guaranteed to yield identical validation results
for a given schema, regardless of their original formatting.

### Non-JSON Inputs

It is possible to use JSON Schema with a superset of the JSON Schema data model,
where an input may be outside any of the six JSON data types.
With such an input, most validation keywords will not be useful,
as they will always pass or always fail.  Annotations are unaffected.

A specification building on JSON Schema could define support for a
superset of the JSON data model.
A schema using that specification might require the same superset.
For example, a schema directly using CBOR byte string values in "enum",
would not be a JSON document.

Input equality ({{equal}}) is defined only for values in the JSON data model.
A specification that extends the data model needs to define equality
for the values it adds; otherwise the behavior of "const" and "enum" for
those values is undefined.

## Keywords

To ensure interoperability, all JSON Schema keywords, whether
defined in this specification or elsewhere, MUST define
their behavior in terms of the categories defined in {{terminology}}
and described in detail under {{keyword-behaviors}}.

A JSON Schema object MAY contain properties which are not
recognized as known schema keywords.
The behavior of such keywords is governed by {{unrecognized}}.

An empty schema is a JSON Schema with no properties, or only unknown
properties.


## Fragment Identifiers {#fragments}

In accordance with section 3.1 of {{!RFC6839}},
the syntax and semantics of fragment identifiers specified for
any +json media type SHOULD be as specified for "application/json".
(At publication of this document, there is no fragment identification
syntax defined for "application/json".)

Additionally, the "application/schema+json" media type supports two
fragment identifier structures: plain names and JSON Pointers.
The "application/schema-instance+json" media type supports one
fragment identifier structure: JSON Pointers.

The use of JSON Pointers as URI fragment identifiers is described in
{{!RFC6901}}.
For "application/schema+json", which supports two fragment identifier syntaxes,
fragment identifiers matching the JSON Pointer syntax, including the empty string,
MUST be interpreted as JSON Pointer fragment identifiers.

Per the W3C's best practices for fragment identifiers
({{?W3C.WD-fragid-best-practices-20121025}}),
plain name fragment identifiers in "application/schema+json" are reserved for referencing
locally named schemas.  All fragment identifiers that do
not match the JSON Pointer syntax MUST be interpreted as
plain name fragment identifiers.

Defining and referencing a plain name fragment identifier within an
"application/schema+json" document are specified
in the ["$anchor" keyword](#anchors) section.

## Other General Considerations

### Required and recommended vocabularies

This document defines a core vocabulary of keywords that MUST be supported by any
implementation.  Its keywords are each prefixed
with a "$" character to emphasize their required nature.  This vocabulary
is essential to the functioning of the "application/schema+json" media
type, and is used to bootstrap the loading of other vocabularies.

This document further defines a RECOMMENDED set of additional vocabularies
for standard use.

These vocabularies together compose the standard JSON Schema dialect,
which serves as the default dialect as discussed in {{default-dialect}}.

### Requirements for handling extensions {#extending}

Additional schema keywords and schema vocabularies MAY be defined
by any entity.  Save for explicit agreement, schema authors SHALL NOT
expect these additional keywords and vocabularies to be supported by
implementations that do not explicitly document such support.
Keywords that an implementation does not support are considered
to be unrecognized; their behavior is governed by {{unrecognized}}.

Implementations MAY provide the ability to register or load handlers
for vocabularies that they do not support directly.  The exact mechanism
for registering and implementing such handlers is implementation-dependent.


### Validation and Annotation {#val-ann}

JSON Schema validation applies the rules of a JSON Schema to determine
if an input is in the valid set for that schema.
An instance location that satisfies all asserted constraints is then
annotated with any keywords that contain non-assertion information,
such as descriptive metadata and usage hints.

Each schema object is independently evaluated against each input location
to which it applies.  This greatly simplifies implementation requirements
by ensuring that implementations do not need to maintain state across
the document-wide validation process.  Keywords MUST NOT modify the input
during evaluation.  Annotations MAY be used to indicate that modification
is desired, however the exact mechanism of modification is deferred to
applications or other specifications building on JSON Schema.

In all validator implementations, equivalent JSON values MUST return the same validation result and annotations. For example, selection between equivalent character escapes, or use of whitespace, does not affect the result. This also means that a validation keyword MUST NOT accept or reject based on third factors (those factors besides the schema and the input itself). A separate "outside verification" scheme that queries external data sources is possible, but outside the scope of this document.

This specification defines a set of assertion keywords, as well as a small vocabulary
of metadata keywords that can be used to annotate the JSON instance with
useful information.

Implementations MAY allow configuring annotations
in such ways as limiting output to certain annotation keywords, aggregating values together, or other features to enhance performance.
Implementations MAY allow annotation output to be bypassed entirely.

Annotations MAY be presented as a single data structure, or as a stream of events, however if the input is rejected during processing, this voids all annotations previously emitted from that input.
See {{relevance}} for detailed guidance on when previously emitted annotations MUST be discarded.

# Vocabulary for Core Keywords {#core-keywords}

Core keywords MUST be implemented by any implementation indicating support
for the "application/schema+json" media type.

The behavior of a false value for this vocabulary (and only this
vocabulary) is undefined, as is the behavior when "$vocabulary"
is present but the Core vocabulary is not included.  However, it
is RECOMMENDED that implementations detect these cases and raise
an error when they occur.  It is not meaningful to declare that
a meta-schema optionally uses Core.



The current URI for the Core vocabulary is:

&lt;https://json-schema.org/draft/2020-12/vocab/core&gt;.

The current URI for the corresponding meta-schema is:

[https://json-schema.org/draft/2020-12/meta/core](https://json-schema.org/draft/2020-12/meta/core).

While the "$" prefix is not formally reserved for the Core vocabulary,
it is RECOMMENDED that extension keywords (in vocabularies or otherwise)
begin with a character other than "$" to avoid possible future collisions.


## Environment

Environment keywords MUST be read by implementations before other keywords
may be evaluated, as they are capable of impacting the behavior of other keywords.

### "$schema"

The "$schema" keyword is both used as a JSON Schema dialect identifier and
as the identifier of a resource which is itself a JSON Schema, which describes the
set of valid schemas written for this particular dialect.

The value of this keyword MUST be a full `URI`
({{!RFC3986, Section 3}}) and this URI MUST be normalized.
The current schema MUST be an instance of the meta-schema identified by this URI.



If this URI identifies a retrievable resource, that resource SHOULD be of
media type "application/schema+json".

The "$schema" keyword SHOULD be used in the document root schema object,
and MAY be used in the root schema objects of embedded schema resources.
It MUST NOT appear in non-resource root schema objects.  If absent from
the document root schema, the resulting behavior is implementation-defined,
however, using this specification's default dialect ({{default-dialect}})
is RECOMMENDED.

Values for this property are defined elsewhere in this and other documents,
and by other parties.

### "$vocabulary" {#vocabulary-keyword}

The "$vocabulary" keyword is used in meta-schemas.  It is part of the core
syntax because it bootstraps extended functionality,
but its details are explained in {{vocabularies}}
and syntax in {{vocabulary-keyword-extended}}.

### "$id" {#id-keyword}

The $id keyword identifies a schema resource with its *canonical URI* (in the
sense of {{?RFC6596}}). Explicit identification makes it easier for a schema to be
referenced, especially from other schemas, allowing re-use, modularity and
extensibility of schemas.  An explicit identifier is a more stable way to reference
a schema than its location (either its URL on the Web or as a location within
the structure of a parent schema).

Requirements on $id value:

* MUST be a string
* MUST be a valid URI reference ({{!RFC3986, Section 4.1}})
* SHOULD be normalized
* MUST NOT have a fragment ({{!RFC3986, Section 3.5}})

The value of an $id may be a full URI or a *relative reference*
({{!RFC3986, Section 4.2}}). When a relative URI is used, knowing the base URI
becomes important.  Read {{relative-refs}} and {{id-examples}} to understand
how that must be done.

Note that an URI does not have to be a URL. Even if it is a URL, the URL may not
resolve and return a schema, and implementations are warned against automatically
resolving network references to fetch schemas (see
{{loading-schemas}}). Nevertheless, the URI still identifies the schema.

The presence of "$id" in a subschema indicates that the subschema constitutes
a distinct schema resource within a single schema document.

See also the $anchor keyword ({{anchors}}) for naming subschemas, and the
$ref keyword ({{refs}}) in which $id and $anchor values are frequently used.


#### Identifying the root schema

The root schema of a JSON Schema document SHOULD contain an "$id" keyword
with an absolute-URI ({{!RFC3986, Section 4.3}}; containing a scheme,
but no fragment).

### "$anchor" and "$dynamicAnchor" {#anchors}

Using JSON Pointer fragments requires knowledge of the structure of the schema.
When writing schema documents with the intention to provide re-usable
schemas, it may be preferable to use a plain name fragment that is not tied to
any particular structural location.  This allows a subschema to be relocated
without requiring JSON Pointer references to be updated.

The "$anchor" and "$dynamicAnchor" keywords are used to specify such
fragments.  They are identifier keywords that can only be used to create
plain name fragments.

The base URI to which the resulting fragment is appended is the canonical
URI of the schema resource containing the "$anchor" or "$dynamicAnchor"
in question.  As discussed in the previous section, this is either the
nearest "$id" in the same or parent schema object, or the base URI
for the document as determined according to RFC 3986.

Separately from the usual usage of URIs, "$dynamicAnchor"
indicates that the fragment is an extension point when used with
the "$dynamicRef" keyword.  This low-level, advanced feature
makes it easier to extend recursive schemas such as the meta-schemas,
without imposing any particular semantics on that extension.
See the section on ["$dynamicRef"](#refs)
for details.

In most cases, the normal fragment behavior both suffices and
is more intuitive.  Therefore it is RECOMMENDED that "$anchor"
be used to create plain name fragments unless there is a clear
need for "$dynamicAnchor".

If present, the value of this keyword MUST be a string and MUST start with
a letter (\[A-Za-z\]) or underscore ("\_"), followed by any number of letters,
digits (\[0-9\]), hyphens ("-"), underscores ("\_"), and periods (".").
This matches the US-ASCII part of XML's NCName production, per {{XMLNS}}.

#### Example {#anchor-example}

In this example, more than one property can hold an address object. The
address object is defined under a nested "$defs" so that utility schemas can
be gathered under "utils".  To ensure references continue working even if
this nested "utils" arrangement is changed, the model is given an anchor and
the anchor is used to refer to it.  The extra layers and names are not
needed in a schema this short, but in a much larger schema they could
help with maintainability and readability.

~~~~~~~~~~
{::include ./examples/anchor.json}
~~~~~~~~~~

For an example of `$dynamicAnchor` see {{recursive-example}}.

## Definitions and References

### "$ref" and "$dynamicRef" {#refs}

The "$ref" and "$dynamicRef" keywords are applicator keywords used to
reference a schema. Their results are the results of the referenced schema.

As the values of "$ref" and "$dynamicRef" are URI References, this allows
the possibility to externalise or divide a schema across multiple files,
and provides the ability to validate recursive structures through
self-reference.

The resolved URI produced by these keywords is not necessarily a network
locator, only an identifier. Even if it is a network locator,
implementations should refer to {{loading-schemas}} about loading
such schemas.

The value of the "$ref" keyword MUST be a string which is a URI-Reference.
Resolved against the current URI base, it produces the URI of the schema
to apply.  This resolution is safe to perform on schema load, as the
process of evaluating an input cannot change how the reference resolves.


The "$dynamicRef" keyword is an applicator that allows for deferring the
full resolution until runtime, at which point it is resolved each time it is
encountered while evaluating an input.

Together with "$dynamicAnchor", "$dynamicRef" implements a cooperative
extension mechanism that is primarily useful with recursive schemas
(schemas that reference themselves).  Both the extension point and the
runtime-determined extension target are defined with "$dynamicAnchor",
and only exhibit runtime dynamic behavior when referenced with
"$dynamicRef".

The value of the "$dynamicRef" property MUST be a string which is
a URI-Reference.  Resolved against the current URI base, it produces
the URI used as the starting point for runtime resolution.  This initial
resolution is safe to perform on schema load.

If the initially resolved starting point URI includes a fragment that
was created by the "$dynamicAnchor" keyword, the initial URI MUST be
replaced by the URI (including the fragment) for the outermost schema
resource in the [dynamic scope](#scopes) that defines
an identically named fragment with "$dynamicAnchor".

Otherwise, its behavior is identical to "$ref", and no runtime
resolution is needed.

For an example of `$ref`, see the example of `$anchor` above in {{anchor-example}}.
For an example of `$dynamicRef`, see {{recursive-example}}.

### "$defs" {#defs}

The "$defs" keyword reserves a location for schema
authors to inline re-usable JSON Schemas into a more general schema.
The keyword does not directly affect the validation result.

This keyword's value MUST be an object.
Each member value of this object MUST be a valid JSON Schema.

### Example {#defs-example}

In this partial schema for an IMAP folder representation in JSON,
a reusable definition for 32-bit unsigned integers is factored out and
referenced in multiple property definitions.

~~~~~~~~~~
{::include ./examples/defs-example.json}
~~~~~~~~~~

## "$comment"

This keyword reserves a location for comments from schema authors
to readers or maintainers of the schema.

The value of this keyword MUST be a string. Implementations MUST NOT present this
string to end users.  Tools for editing schemas SHOULD support displaying and
editing this keyword.  The value of this keyword MAY be used in debug or error
output which is intended for developers making use of schemas.

Schema vocabularies SHOULD allow "$comment" within any object containing
vocabulary keywords.  Implementations MAY assume "$comment" is allowed
unless the vocabulary specifically forbids it.  Vocabularies MUST NOT
specify any effect of "$comment" beyond what is described in this
specification.

Tools that translate other media types or programming languages
to and from application/schema+json MAY choose to convert that media type or
programming language's native comments to or from "$comment" values.
The behavior of such translation when both native comments and "$comment"
properties are present is implementation-dependent.

Implementations MAY strip "$comment" values at any point during processing.
In particular, this allows for shortening schemas when the size of deployed
schemas is a concern.

Implementations MUST NOT take any other action based on the presence, absence,
or contents of "$comment" properties.  In particular, the value of "$comment"
MUST NOT be produced as an annotation result.

For an example using `$comment`, see {{defs-example}} above, where a comment
explains to schema maintainers where a value limit comes from.

# Vocabulary for Subschema Applicators {#subschema-keywords}

This section defines keywords that
are RECOMMENDED for use as the basis of other vocabularies.

Meta-schemas that do not use "$vocabulary" SHOULD be considered to
require this vocabulary as if its URI were present with a value of true.

The current URI for this vocabulary, known as the Applicator vocabulary, is:

&lt;https://json-schema.org/draft/2020-12/vocab/applicator&gt;.

The current URI for the corresponding meta-schema is:

[https://json-schema.org/draft/2020-12/meta/applicator](https://json-schema.org/draft/2020-12/meta/applicator).

## Keyword Independence

Schema keywords typically operate independently, without
affecting each other's outcomes.

For schema author convenience, there are some exceptions among the
keywords in this vocabulary:

* "additionalProperties", whose behavior is defined in terms of
  "properties" and "patternProperties"
* "items", whose behavior is defined in terms of "prefixItems"
* "contains", whose behavior is affected by the presence and value of
  "minContains", in the Validation vocabulary

## Keywords for Applying Subschemas in Place {#in-place}

These keywords apply subschemas to the same location in the input
as the parent schema is being applied.  They allow combining
or modifying the subschema results in various ways.

With the exception of the cooperative "if", "then", and "else" keywords,
subschemas of these keywords evaluate the input completely independently
such that the results of one such subschema MUST NOT impact the results of sibling
subschemas.  Therefore subschemas may be applied in
any order.

"if", "then", and "else" MUST NOT interact with each other across
subschema boundaries.  In other words, an "if" in one
branch of an "allOf" MUST NOT have an impact on a "then"
or "else" in another branch.

There is no default behavior for "if", "then", or "else"
when they are not present.  In particular, they MUST NOT
be treated as if present with an empty schema, and
when "if" is not present, both "then" and "else" MUST be
entirely ignored.


### "allOf" {#allOf}

This keyword's value MUST be a non-empty array.
Each item of the array MUST be a valid JSON Schema.

This keyword accepts only if every subschema in its value accepts the input.

The `allOf` keyword is useful for combining multiple conditionals
in a schema.  See the example for `if` below in {{allof-if-example}}.

#### Example {#allof-multiple-inheritance-example}

Another example of the utility of `allOf` is multiple inheritance.
In this example, a project has all of the properties of a task
and a collection.

~~~~~~~~~~
{::include ./examples/allOf-multiple-inheritance.json}
~~~~~~~~~~

### "anyOf"

This keyword's value MUST be a non-empty array.
Each item of the array MUST be a valid JSON Schema.

This keyword accepts only if at least one schema in its value accepts the input.

Note that in general all subschemas MUST be examined to ensure that
keyword dependencies from each subschema are discovered, although
see {{keyword-behaviors}} for possible short-circuiting conditions.

Examples of using anyOf:

* Defining objects that can satisfy one or more schemas,
such as attachments that can be a `note` or a `task` OR satisfy both schemas.

* Requiring alternate fields in an object, when combined with the "required" keyword: a
contact could require a `work_email` or require a `work_phone`, and putting
both `required` keywords inside the `anyOf` keyword allows either to satisfy the schema.

### "oneOf"

This keyword's value MUST be a non-empty array.
Each item of the array MUST be a valid JSON Schema.

This keyword accepts only if exactly one schema in its value accepts the input.

Similar to anyOf and allOf, oneOf can be used in combination with object
definitions to allow only one object definition to be satisfied.  Compare
to the example for "anyOf": using "oneOf" with an attachment envelope
would allow the attachment to satisfy the `note` or `task` schema but
not both.  A task might have a duration or a due date but not both.

### "not"

This keyword's value MUST be a valid JSON Schema.

This keyword accepts the input only if its subschema rejects the input.

For example, a product schema could require the property
`expiration_date` if the `validity` property does
NOT have a value equal to `forever`.  Or, if
two properties could either be present or both absent
but not appear at the same time, this can be expressed in many ways but
possibly the briefest is

~~~~~~~~~~
{::include ./examples/not-mutually-exclusive.json}
~~~~~~~~~~

### "if"

This keyword's value MUST be a valid JSON Schema.

This keyword always accepts the input.
However, it affects whether "then" or "else" is evaluated,
depending on whether its subschema accepts or rejects the input.

As applicable, annotations are produced from its subschema in the usual way
(when the subschema accepts), and regardless of whether "then" or "else" is present.

#### Example {#allof-if-example}

This shows how the `if` keyword can be
conditionally restrict a "postal-code" value on the "country" value.

~~~~~~~~~~
{::include ./examples/allOf-if-conditionals.json}
~~~~~~~~~~

### "then"

This keyword's value MUST be a valid JSON Schema.

When an adjacent "if" is present and its subschema accepts the input,
this keyword's result is the result of the "then" subschema evaluating the same input.
Otherwise this keyword is ignored.

This keyword has no effect when "if" is absent, or
when its subschema rejects the input.
Implementations MUST NOT evaluate
the input against this keyword, for either validation
or annotation production purposes, in such cases.

See the example above in {{allof-if-example}} for
a constraint added in a `then`, conditionally upon the `if` statement,
and below for an example using if/then/else.

### "else"

This keyword's value MUST be a valid JSON Schema.

When an adjacent "if" is present and its subschema rejects the input,
this keyword's result is the result of the "else" subschema evaluating the same input.
Otherwise this keyword is ignored.

This keyword has no effect when "if" is absent, or
when the input is accepted by its
subschema.  Implementations MUST NOT evaluate
the input against this keyword, for either validation
or annotation production purposes, in such cases.

~~~~~~~~~~
{::include ./examples/if-then-else-example.json}
~~~~~~~~~~

### "dependentSchemas"

This keyword specifies subschemas that are evaluated whenever the input
is an object and contains a certain property.

This keyword's value MUST be an object.
Each value in the object MUST be a valid JSON Schema.

If the object key is a property in the instance, the entire
input must be accepted by the subschema.  Its use is
dependent on the presence of the property.

Omitting this keyword has the same behavior as an empty object.

#### Example of requiring rejection reason if rejection date is set

~~~~~~~~~~
{::include ./examples/dependentSchemas.json}
~~~~~~~~~~

## Keywords for Applying Subschemas to Arrays

Each of these keywords defines a rule for applying its
subschema(s) to array items, and combining their results.

### "prefixItems"

The value of "prefixItems" MUST be a non-empty array of valid JSON Schemas.

This keyword accepts an array input only if every subschema accepts
the input item at the same array index, if any.  This keyword
does not constrain the length of the array.  If the array is longer
than this keyword's value, this keyword only validates items in the input
up to the size of the keyword value.

Omitting this keyword has the same assertion behavior as
an empty array.

~~~~~~~~~~
{::include ./examples/prefixItems.json}
~~~~~~~~~~

### "items"

The value of "items" MUST be a valid JSON Schema.

This keyword accepts the input only if its subschema accepts every item
at an index not covered by the adjacent prefixItems
(or every item, if prefixItems is absent).

Omitting this keyword has the same assertion behavior as
the empty schema.

Examples of `items` appear in the examples for `prefixItems` and
`contains`, immediately above and below this section.

### "contains"

The value of this keyword MUST be a valid JSON Schema.

This keyword accepts an array input only if the number of elements
accepted by its subschema is within the inclusive range of
the minimum and (if any) maximum number of occurrences.

The minimum and maximum numbers of occurrences are provided by the
"minContains" and "maxContains" keywords, respectively, within the
same schema object as "contains".  If "minContains" is absent, the
minimum SHALL be 1.  If "maxContains" is absent, the maximum SHALL
be unbounded.

In general, the subschema MUST be applied to every array element
even after enough matches to satisfy "minContains" and "maxContains"
have been found, in order to support
keyword dependencies, although see {{keyword-behaviors}} for
conditions under which short-circuiting is possible.

~~~ json
{::include ./examples/contains-assignees.json}
~~~

## Keywords for Applying Subschemas to Objects

Each of these keywords defines a rule for applying its
subschema(s) to object
properties and combining their results.

### "properties"

The value of "properties" MUST be an object.
Each value of this object MUST be a valid JSON Schema.

This keyword accepts only if, for every name that appears in both
the input and as a name within this keyword's value,
the subschema accepts the corresponding input property value.

Omitting this keyword has the same assertion behavior as
an empty object.

In this example, the properties of a simple contact record are defined,
with two properties required.

~~~~~~~~~~
{::include ./examples/properties-additional.json}
~~~~~~~~~~


### "additionalProperties" {#additionalProperties}

The value of "additionalProperties" MUST be a valid JSON Schema.

The behavior of this keyword depends on the presence of
"properties" and "patternProperties" within the same schema object.
Validation with "additionalProperties" applies only to the child
values of input names that do not appear in "properties"
or match regular expressions in "patternProperties".

This keyword accepts only if the keyword's subschema accepts
all such properties.

Omitting this keyword has the same assertion behavior as
an empty schema.

One of the most frequent examples of using "additionalProperties" is to
give it a value of `false` to forbid all unspecified properties.
See the "X" and "Y" point coordinate example in {{impl-deps}}
for an example of this.

In the example above for {{properties}}, the "phone_numbers" field
can have any internal properties with names such as "home", "office" or
"cell", but the value for any property inside "phone_numbers" is
constrained to the format of a phone number by "additionalProperties".

### "patternProperties"

The value of "patternProperties" MUST be an object. Each property name
of this object SHOULD be a valid regular expression, according to the
ECMA-262 regular expression dialect. Each property value of this object
MUST be a valid JSON Schema.

This keyword accepts only if, for each input name that matches any
of those regular expressions, the corresponding property value
is accepted by each matching subschema.
Recall: Regular expressions are not implicitly anchored.

Omitting this keyword has the same assertion behavior as
an empty object.

In this example, an alternative to the schema example in {{properties}},
phone numbers are instead represented as top-level fields ending in "_phone".
A field like "office_phone" is constrained to the format given.

~~~~~~~~~~
{::include ./examples/properties-pattern.json}
~~~~~~~~~~

### "propertyNames"

The value of "propertyNames" MUST be a valid JSON Schema.

If the input is an object, this keyword accepts only if every property name in
the input is accepted by the keyword's subschema.
Note the property name that the schema is testing will always be a string.

Omitting this keyword has the same behavior as an empty schema.

In this example, the "participants" field can have zero or one of each of the
roles for an incident response process, but no undefined roles.

~~~~~~~~~~
{::include ./examples/propertyNames.json}
~~~~~~~~~~

# Vocabulary for Unevaluated Locations

The purpose of these keywords is to enable schema authors to apply
subschemas to array items or object properties that have not been
successfully evaluated within the current schema evaluation or any of its
relevant and valid sub-evaluations (see {{relevance}}).

Meta-schemas that do not use "$vocabulary" SHOULD be considered to
require this vocabulary as if its URI were present with a value of true.

The current URI for this vocabulary, known as the Unevaluated Applicator
vocabulary, is:

&lt;https://json-schema.org/draft/2020-12/vocab/unevaluated&gt;.

The current URI for the corresponding meta-schema is:

[https://json-schema.org/draft/2020-12/meta/unevaluated](https://json-schema.org/draft/2020-12/meta/unevaluated).

## Keyword Independence

Schema keywords typically operate independently, without
affecting each other's outcomes. However, the keywords in this
vocabulary are notable exceptions:

* "unevaluatedItems", whose behavior depends on "prefixItems",
"items", "contains", and itself
* "unevaluatedProperties", whose behavior depends on "properties",
"patternProperties", "additionalProperties" and itself

## "unevaluatedItems" {#unevaluatedItems}

The value of "unevaluatedItems" MUST be a valid JSON Schema.

The "unevaluatedItems" subschema MUST be applied only to those
items that were *not* evaluated by "prefixItems", "items", or
"contains" in the current schema evaluation or a successful
sub-evaluation, or by "unevaluatedItems" in a successful
sub-evaluation.

This means that "prefixItems", "items", "contains",
and all in-place applicators MUST be evaluated before this keyword can
be evaluated.  Authors of extension keywords MUST NOT define an in-place
applicator that would need to be evaluated after this keyword.

Omitting this keyword has the same assertion behavior as
an empty schema.

The `unevaluatedItems` keyword can be very similar to the `items` keyword in
some examples, like the example in {{impl-deps}} where `prefixItems`
is used to define exactly three items in a list and further items are forbidden,
and in that example `unevaluatedItems` could replace `items`.  Here's an example
where `unevaluatedItems` is doing work that could not be done by `items`, constraining
a list to be only numbers (and the first two numbers must be geospatial points).
An input with seven numbers in a list might validate, but an input with a string
would fail on `unevaluatedItems` because the string was not evaluated by the
`items` definition.

~~~~~~~~~~
{::include ./examples/unevaluatedItems-example.json}
~~~~~~~~~~

## "unevaluatedProperties"

The value of "unevaluatedProperties" MUST be a valid JSON Schema.

The "unevaluatedProperties" subschema MUST be applied only to those
properties that were *not* evaluated by "properties",
"patternProperties", or "additionalProperties"
in the current schema evaluation or a successful
sub-evaluation, or by "unevaluatedProperties" in a successful
sub-evaluation.

This means that "properties", "patternProperties", "additionalProperties",
and all in-place applicators MUST be evaluated before this keyword can
be evaluated.  Authors of extension keywords MUST NOT define an in-place
applicator that would need to be evaluated after this keyword.

Omitting this keyword has the same assertion behavior as
an empty schema.

As an example of using unevaluatedProperties, imagine a schema similar
to the one in {{unevaluatedItems}} but instead of a list, the geospatial
data is an object such as

~~~
  {"lat": 37.77, "long": -122.42, "dist": 34.1, "alt": 35}
~~~

The additional values could all be constrained to numbers using

~~~
  "unevaluatedProperties": { "type": "number" }
~~~

# Vocabulary for Validation Assertions {#validation-keywords}

Validation keywords in a schema impose requirements for successful validation of an
input.  These keywords are all assertions without any annotation behavior.

Meta-schemas that do not use "$vocabulary" SHOULD be considered to
require this vocabulary as if its URI were present with a value of true.

The current URI for this vocabulary, known as the Validation vocabulary, is:

&lt;https://json-schema.org/draft/2020-12/vocab/validation&gt;.

The current URI for the corresponding meta-schema is:

[https://json-schema.org/draft/2020-12/meta/validation](https://json-schema.org/draft/2020-12/meta/validation).

## Validation Keywords for Any Instance Type {#general}

### "type"

The value of this keyword MUST be either a string or an array. If it is
an array, elements of the array MUST be strings and MUST be unique.

String values MUST be one of the six primitive types
("null", "boolean", "object", "array", "number", or "string"),
or "integer" which matches any number with a zero fractional part.

If the value of "type" is a string, this keyword accepts exactly when
its type matches the type represented by the value of the string.

If the value of "type" is an array, this keyword accepts exactly when
its type matches any of the types indicated by the strings in the array.

### "enum" {#enum}

The value of this keyword MUST be an array. This array SHOULD have at
least one element. Elements in the array SHOULD be unique.

This keyword accepts exactly when the input is
[equal to](#equal) one of the elements in this keyword's array value.

Elements in the array might be of any type, including null.

### "const"

The value of this keyword MAY be of any type, including null.

Use of this keyword is functionally equivalent to an
enum ({{enum}}) with a single value.

This keyword accepts exactly when the input is
[equal to](#equal) the value of the keyword.

## Validation Keywords for Numeric Inputs (number and integer) {#numeric}

### "multipleOf" {#multipleOf}

The value of "multipleOf" MUST be a number, strictly greater than 0.

With a numeric input value, this keyword accepts the input only if division by this keyword's value yields an integer.

~~~ json
{::include ./examples/quantity-multipleOf.json}
~~~

This product is only sold in six-packs, so "quantity" must be a
multiple of 6; an order that does not specify "quantity" defaults
to a single pack.

### "maximum"

The value of "maximum" MUST be a number, representing an inclusive upper limit
for a numeric input value.

If the input value is a number, then this keyword only accepts inputs
less than or exactly equal to "maximum".

See the example for {{unevaluatedItems}} which includes the "maximum" keyword as well.

### "exclusiveMaximum"

The value of "exclusiveMaximum" MUST be a number, representing an exclusive upper
limit for a numeric input value.

If the input value is a number, then this keyword only accepts inputs
strictly less than (not equal to) "exclusiveMaximum".

### "minimum"

The value of "minimum" MUST be a number, representing an inclusive lower limit
for a numeric input value.

If the input value is a number, then then this keyword only accepts inputs
greater than or exactly equal to "minimum".

### "exclusiveMinimum"

The value of "exclusiveMinimum" MUST be a number, representing an exclusive lower
limit for a numeric input value.

If the input value is a number, then this keyword only accepts inputs
strictly greater than (not equal to) "exclusiveMinimum".

~~~ json
{::include ./examples/discount-exclusiveMinimum.json}
~~~

A discount of 0% is not a discount at all, so it is excluded by
"exclusiveMinimum", while a discount of 100% is a valid (if extreme)
value, so it is included by "maximum".

## Validation Keywords for Strings {#string}

### "maxLength"

The value of this keyword MUST be a non-negative integer.

This keyword accepts a string input value only if its
length is less than, or equal to, the value of this keyword.

The length of a string input value is defined as the number of its
characters as defined by {{RFC8259}}.

### "minLength"

The value of this keyword MUST be a non-negative integer.

This keyword accepts a string input value only if its
length is greater than, or equal to, the value of this keyword.

The length of a string input value is defined as the number of its
characters as defined by {{RFC8259}}.

Omitting this keyword has the same behavior as a value of 0.

### "pattern" {#pattern}

The value of this keyword MUST be a string. This string SHOULD be a
valid regular expression, according to the ECMA-262 regular expression
dialect.

This keyword accepts a string input value only if the regular
expression matches the value. Recall: regular
expressions are not implicitly anchored.

An example including "pattern" can be found in {{allof-if-example}}.

## Validation Keywords for Arrays

### "maxItems"

The value of this keyword MUST be a non-negative integer.

This keyword accepts an array input value only if its size is
less than, or equal to, the value of this keyword.

### "minItems"

The value of this keyword MUST be a non-negative integer.

This keyword accepts an array input value only if its size is
greater than, or equal to, the value of this keyword.

Omitting this keyword has the same behavior as a value of 0.

### "uniqueItems"

The value of this keyword MUST be a boolean.

If this keyword has boolean value false, this keyword is ignored (vacuously accepts).
If it has boolean value true, this keyword accepts only array inputs where no two elements are equal ({{equal}}).

Omitting this keyword has the same behavior as a value of false.

~~~ json
{::include ./examples/labels-uniqueItems.json}
~~~

In this example, an object may have at most five labels ("maxItems"), and the same
label cannot be applied twice ("uniqueItems").


### "maxContains"

The value of this keyword MUST be a non-negative integer.

This keyword SHALL be ignored by itself (it implicitly succeeds); its validation
effect is to modify the behavior of "contains" by setting the maximum
number of array elements permitted to match the "contains" schema.

As an example of `maxContains` and how it modifies `contains`, the example
in {{contains}} constrains the assignees list to contain maximum one
assignee of type 'owner', though other types of assignees are unlimited.

### "minContains"

The value of this keyword MUST be a non-negative integer.

This keyword SHALL be ignored by itself (it implicitly succeeds); its validation
effect is to modify the behavior of "contains" by modifying the minimum
number of array elements required to match the "contains" schema.

Omitting this keyword has the same behavior as a value of 1.

The example for `contains` and `maxContains` could easily be imagined
to use `minContains` instead.  An exercise for the reader is to extend
the example in {{contains}} to require the assignees list to have
exactly one owner AND at least one reviewer (hint: using `allOf` is one solution).

## Validation Keywords for Objects

### "maxProperties"

The value of this keyword MUST be a non-negative integer.

This keyword accepts an object input only if its
number of properties is less than, or equal to, the value of this
keyword.

~~~ json
{::include ./examples/contact-maxProperties.json}
~~~

In this example, a contact record must have exactly one primary contact method.
The value of "minProperties" rules out giving none, and "maxProperties" rules out
giving more than one.

### "minProperties" {#minProperties}

The value of this keyword MUST be a non-negative integer.

This keyword accepts an object input only if its
number of properties is greater than, or equal to, the value of this
keyword.

Omitting this keyword has the same behavior as a value of 0.


### "required"

The value of this keyword MUST be an array.
Elements of this array, if any, MUST be strings, and MUST be unique.

This keyword accepts an object input only if every item in the array is
the name of a property in the object.

Omitting this keyword has the same behavior as an empty array.

### "dependentRequired"

The value of this keyword MUST be an object.  Properties in
this object, if any, MUST be arrays.  Elements in each array,
if any, MUST be strings, and MUST be unique.

This keyword specifies properties that are required if a specific
other property is present.  Their requirement is dependent on the
presence of the other property.

This keyword accepts if, for each name that appears in both
the input object and as a name within this keyword's value, every
item in the corresponding array is also the name of a property
in the input object.

Omitting this keyword has the same behavior as an empty object.

~~~ json
{::include ./examples/meeting-dependentRequired.json}
~~~

In this example, a meeting invitation can have neither "startTime" nor "endTime",
but it cannot give an "endTime" without also giving a "startTime".

# Vocabulary for Syntax Checking With "format" {#format-vocab}

## Foreword

Structural validation alone may be insufficient to allow an application to correctly
utilize certain values. The "format" keyword is defined to allow schema
authors to indicate that a value is expected to follow a syntax defined
by an authoritative resource, such as an RFC or other external specification.

Format validation relies on what's in the schema and the input, not on
facts in the world.
For example, "email" indicates that a string is expected to be written as an
email address; it does not say whether that address exists, what it is used for, or
whether mail sent to it would be delivered.  Likewise, "date" indicates that
a string is written as a full date, not whether that date is a birth date,
a deadline, or a date in the past.

Some schema authors will wish to go beyond the syntax validation offered by
`format` attributes.  Several choices can help achieve this and can be combined:

  * Do additional processing after JSON Schema validation
  * Use "title" and "description" for soft guidance
  * Use `pattern` possibly alongside `format` to add regular expression constraints
  * Register a new format attribute ({{iana-format}})
  * Define keywords in a custom vocabulary to add new constraints, especially
  constraints that go beyond syntactic

The value of this keyword is called a format attribute. It MUST be a string. A
format attribute can generally only validate a given set of input types. If
the type of the input is not in this set, validation for this
format attribute and input SHOULD succeed.  All format attributes defined
in this section apply to strings, but a format attribute can be specified
to apply to any input type in the [input data model](#input).

The format keyword is part of two vocabularies, both required.  The
format-assertion vocabulary requires implementations to check formats
as required in this specification, and the format-annotation vocabulary
requires implementations to create annotations for `format` if annotations
are enabled.  Special-purpose meta-schemas may require one or neither of
these, whereas the official JSON Schema meta-schema requires both.

Format-assertion: `https://json-schema.org/draft/2020-12/vocab/format-assertion`

Format-annotation: `https://json-schema.org/draft/2020-12/vocab/format-annotation`

## Overview of Defined Formats {#format-overview}

This section is non-normative.  It summarizes the format attributes defined
in this specification.  Each row links to the section with the normative definition.
All of these format attributes apply to strings.

| Format | Accepts a string written as | Example |
|---|---|---|
| `date-time` ({{format-date-time}}) | A date and time with a time zone offset | `2026-09-30T14:30:00Z` |
| `date` ({{format-date}}) | A full calendar date | `2026-09-30` |
| `time` ({{format-time}}) | A time of day with a time zone offset | `14:30:00+02:00` |
| `duration` ({{format-duration}}) | An RFC 3339 duration | `P3DT4H` |
| `email` ({{format-email}}) | An email address (ASCII only) | `user@example.com` |
| `idn-email` ({{format-idn-email}}) | An email address, allowing non-ASCII characters | `user@example.com` |
| `hostname` ({{format-hostname}}) | An Internet host name (ASCII only) | `www.example.com` |
| `idn-hostname` ({{format-idn-hostname}}) | A host name, allowing non-ASCII characters | `www.example.com` |
| `ipv4` ({{format-ipv4}}) | An IPv4 address in dotted-quad form | `192.0.2.1` |
| `ipv6` ({{format-ipv6}}) | An IPv6 address | `2001:db8::1` |
| `uri` ({{format-uri}}) | A full URI | `https://example.com/a?b=c` |
| `uri-reference` ({{format-uri-reference}}) | A URI or a relative reference | `../a#b` |
| `iri` ({{format-iri}}) | A full IRI, allowing non-ASCII characters | `https://example.com/a` |
| `iri-reference` ({{format-iri-reference}}) | An IRI or a relative reference | `../a#b` |
| `uuid` ({{format-uuid}}) | A UUID, without a `urn:uuid:` prefix | `f81d4fae-7dec-11d0-a765-00a0c91e6bf6` |
| `uri-template` ({{format-uri-template}}) | A URI Template | `https://example.com/users/{id}` |
| `json-pointer` ({{format-json-pointer}}) | A JSON Pointer | `/items/0/name` |
| `relative-json-pointer` ({{format-relative-json-pointer}}) | A Relative JSON Pointer | `1/name` |
| `regex` ({{format-regex}}) | A regular expression in the ECMA-262 dialect | `^[a-z]+$` |
{: title="Format attributes defined by this specification"}


## General Format Implementation Requirements {#format-implementation}

It is RECOMMENDED that implementations use a common parsing library for each format,
or a well-known regular expression.  However, note that parsing libraries often
are too lenient (e.g. accepting date-time values without timezone offsets, or
times without seconds), making reasonable assumptions in order to successfully parse
a value, whereas validation should usually be stricter.

### Format-Annotation Vocabulary

When the implementation is configured to produce annotations
and the format-annotation vocabulary is 'true' in the meta-schema, it
MUST treat the `format` keyword as an annotation, which means that
a process consuming annotation output can see what formats
should apply to which values.  An implementation MUST produce annotations for format
attributes it does not recognize, as for any other format attribute.

### Format-Assertion Vocabulary

When the Format-Assertion vocabulary is 'true' in the meta-schema,
implementations MUST provide full validation support for all of the formats
defined by this specification. Implementations that cannot provide full
validation support MUST NOT validate any input against the schema.
This does not prevent other processing of the schema, such as
checking it against its meta-schema.

An implementation that supports the Format-Assertion vocabulary:

* MUST still produce "format" as an annotation if the implementation
  supports annotation production;
* MUST evaluate "format" as an assertion;
* MUST implement syntactic validation for all format attributes defined
  in this specification, and for any additional format attributes that
  it recognizes, such that there exist possible input values
  of the correct type that will fail validation;
* MUST NOT validate any input against a schema that uses a format
  attribute it does not recognize.


The standard core and validation meta-schema
includes this vocabulary in its "$vocabulary" keyword with a value of false.
(TODO: this should be changed to 'true')


## Dates, Times, and Duration {#format-dates}

These attributes apply to string inputs.

Date and time format names are derived from
{{!RFC3339, Section 5.6}}.  The duration format is given
in {{RFC3339, Appendix A}}.

In addition to the ABNF, RFC 3339 makes requirements that make sure
that dates and times can actually occur ({{RFC3339, Section 5.7}}).  This means that dates like
"2026-02-30T10:00:00Z" are considered invalid, which is common practice
already with JSON Schema.  However, it does not insist on a perfect
job in detecting really-occurrign times and dates.  Leap seconds, for example,
make some values syntactically correct but are rather hard to
identify as times that can or cannot really happen.  Validation implementations should
implement the additional constraints in RFC 3339 as well as the ABNF.

Software libraries for using dates, times and durations sometimes accept values
that are syntactically incorrect according to RFC 3339 rules,
for example values that do follow ISO 8601 {{ISO8601}} but not RFC 3339's profile.  Validation
implementations SHOULD reject these.

### "date-time" {#format-date-time}

A string input is accepted by this attribute if it is
a valid representation according to the "date-time" ABNF rule
(referenced above).

Some notes:

* {{RFC3339, Section 5.6}} mentions space as a possible separator,
  but the ABNF requires a 'T'/'t' to separate date and time.  The
  ABNF is what implementations should follow.
* Lowercase letters 't' and 'z' are legitimate.
* A timezone offset is strictly required.
* Years are strictly four digits even though other standards accept more.

### "date" {#format-date}

A string input is accepted by this attribute if it is
a valid representation according to the "full-date" ABNF rule
(referenced above).

### "time" {#format-time}

A string input is accepted by this attribute if it is
a valid representation according to the "full-time" ABNF rule
(referenced above).

### "duration" {#format-duration}

A string input is accepted by this attribute if it is
a valid representation according to the "duration" ABNF rule
(referenced above).

Some notes about RFC 3339 durations that may help consistency:

 * ISO 8601 defines additional formats like "P0003-06-04T12:30:05"
   but these are not valid in RFC 3339.

 * Negative durations are not allowed.

 * Fractional elements ("PT1.5S") are not allowed.

 * Time elements MUST come after a 'T' to avoid confusing "M" for
   "minute" with "M" for "month".

 * Duration elements can be skipped in only some cases. A
   "zero minutes" duration element can be skipped if the duration
   is "thirty seconds"  ("PT30S") but it cannot be skipped if the
   duration is an hour and thirty seconds ("PT1H0M30S").

 * Week units cannot be combined with year/month units.

## Email Addresses {#format-email-addresses}

These attributes apply to string inputs.

A string input is accepted by these attributes if it is a valid
Internet email address as follows:

### "email" {#format-email}

As defined by the "Mailbox" ABNF rule in
{{!RFC5321, Section 4.1.2}}.  Along with its ABNF definitions, RFC 5321 has additional limitations
on email addresses in {{!RFC5321, Section 4.5.3}} which MUST be enforced.
When the domain is not an address literal, it MUST be a syntactically valid hostname.

A reasonable *starting point* for validation (once line returns are removed) is
this regex, which is NOT a complete implementation without further address checking
(it doesn't check domain-label or IP address rules), and length checking.
Length checking is not required by RFC 5321, but is reasonable considering that
many email implementations don't accept overly long addresses or local parts.

~~~
{::include ./email-format.regex}
~~~

### "idn-email" {#format-idn-email}

As defined by the extended "Mailbox" ABNF rule in
{{!RFC6531, Section 3.3}}.

Note that all strings accepted by the "email" attribute are also
accepted by the "idn-email" attribute.

## Hostnames {#format-hostnames}

These attributes apply to string inputs.

Note that these attributes restrict host names to the form used in protocols,
which is narrower than what users can type into a browser.   Schema authors
who wish to allow values like "Café.example" or "ｅｘａｍｐｌｅ.com" as legitimate
values for a field, but to disallow strings such as "Café Example",
will need to take another approach to constrain values.


### "hostname" {#format-hostname}

Each label follows the preferred name syntax of {{!RFC1034, Section 3.5}}
(letters, digits, and interior hyphens, at most 63 characters),
as relaxed by {{!RFC1123, Section 2.1}} to allow a leading digit.  The whole host name is at most
253 characters.  This includes host names produced using the Punycode algorithm
specified in {{!RFC5891, Section 4.4}}.  Hostnames with "xn--"
do not need to decode to a valid IDN hostname (for example,
xn--ls8h.example or xn--zz.example).

### "idn-hostname" {#format-idn-hostname}

As defined by either RFC 1123 as for hostname, or an
internationalized hostname as defined by
{{!RFC5890, Section 2.3.2.3}}.  The other IDNA2008 documents define
what makes each label valid: the protocol rules in {{!RFC5891}},
the permitted code points in {{!RFC5892}}, and the rules for
right-to-left scripts in {{!RFC5893}}.

Note that all strings accepted by the "hostname" attribute are also
accepted by the "idn-hostname" attribute.

## IP Addresses {#format-ip}

These attributes apply to string inputs.

A string input is accepted by these attributes if it is a valid
representation of an IP address as follows:

### "ipv4" {#format-ipv4}

An IPv4 address according to the "IPv4address" ABNF
rule in {{!RFC3986, Section 3.2.2}}.

### "ipv6" {#format-ipv6}

An IPv6 address as defined in
{{!RFC4291, Section 2.2}}.

## Resource Identifiers {#format-uris}

These attributes apply to string inputs.
Note that all valid URIs are valid IRIs, and all valid URI References are also valid IRI References.

Only general URI format checking is expected for the URI/IRI constraints.
Implementations SHOULD NOT add checks for specific schemes such as http or email URIs,
as this would lead to inconsistent validation results between
implementations.

If per-format URI checking is desired, a schema author could
possibly combine the "uri" format constraint with a `pattern` regex constraint.  Specification
authors can define additional format options in the IANA registry.

Implementors using libraries are cautioned to check if the libraries fix up URIs along with validating them.
For example a library that quietly replaces space with "%20" or treats backslashes as
slashes would miss invalid URIs.  Other URI libraries check the rules of specific schemes
which goes beyond the requirements here.

### "uri" {#format-uri}

A string input is accepted by this attribute if it is
a valid URI, according to {{!RFC3986, Section 3}}.

### "uri-reference" {#format-uri-reference}

A string input is accepted by this attribute if it is a valid URI
Reference (either a URI or a relative-reference),
according to {{!RFC3986, Section 4}}.

### "iri" {#format-iri}

A string input is accepted by this attribute if it is
a valid IRI, according to {{!RFC3987, Section 2.2}}.

### "iri-reference" {#format-iri-reference}

A string input is accepted by this attribute if it is a valid IRI
Reference (either an IRI or a relative-reference),
according to {{!RFC3987, Section 2.2}}.

### "uuid" {#format-uuid}

A string input is accepted by this attribute if it is a valid
string representation of a UUID, according to {{!RFC9562, Section 4}}.

Note that the "uuid" format is for plain UUIDs, not UUIDs in URNs.  An example
is "f81d4fae-7dec-11d0-a765-00a0c91e6bf6".  For UUIDs as URNs, use the "uri" format
with a "pattern", as shown in {{format-uri-schemes}}.

### Checking Scheme-Specific Syntax {#format-uri-schemes}

This section is non-normative.

The "uri", "uri-reference", "iri" and "iri-reference" attributes check only
the generic syntax of resource identifiers.  Schema authors who need the
rules of a particular URI scheme can add them with "pattern" alongside
"format".

For example, {{RFC9562, Section 4}} defines a URN form for UUIDs, such
as "urn:uuid:f81d4fae-7dec-11d0-a765-00a0c91e6bf6".  The following schema
constrains URIs to that form:

~~~~~~~~~~
{::include ./examples/urn-uuid.json}
~~~~~~~~~~

The "format" keyword checks that the string is a URI, and "pattern" adds
the rules of the "urn:uuid" namespace: the prefix, followed by a UUID in
the hex-and-dash form.

## Templates {#format-templates}

### "uri-template" {#format-uri-template}

This attribute applies to string inputs.

A string input is accepted by this attribute if it is a valid URI Template
(of any level), according to {{!RFC6570}}.

Note that URI Templates may be used for IRIs; there is no separate
IRI Template specification.

## JSON Pointers {#format-pointers}

These attributes apply to string inputs.

To allow for both regular and relative JSON Pointers, use "anyOf" or
"oneOf" to indicate support for either format.

### "json-pointer" {#format-json-pointer}

A string input is accepted by this attribute if it
is a valid JSON string representation of a JSON Pointer,
according to {{!RFC6901, Section 5}}.

### "relative-json-pointer" {#format-relative-json-pointer}

A string input is accepted by this attribute if it is a valid
{{!I-D.hha-relative-json-pointer}}.

## Expressions {#format-expressions}

### "regex" {#format-regex}

This attribute applies to string inputs.

A string input is accepted by this attribute if it is a valid
regular expression.  It is RECOMMENDED that implementations determine
validity using the "Pattern" grammar of {{ECMA262}}, Section 22.2.1
in Unicode mode (as with the "u" flag), including its early error
rules in {{ECMA262}}, Section 22.2.1.1.  Implementations that validate
formats MUST accept at least the subset of ECMA-262 defined in
{{regex-interop}}.

# Vocabulary for the Contents of String-Encoded Data {#content}

## Foreword

Annotations defined in this section indicate that an instance contains
non-JSON data encoded in a JSON string.

These properties provide additional information required to interpret JSON data
as rich multimedia documents.  They describe the type of content, how it is encoded,
and/or how it may be validated.  They do not function as validation assertions;
a malformed string-encoded document MUST NOT cause the containing instance
to be considered invalid.

Meta-schemas that do not use "$vocabulary" SHOULD be considered to
require this vocabulary as if its URI were present with a value of true.

The current URI for this vocabulary, known as the Content vocabulary, is:

&lt;https://json-schema.org/draft/2020-12/vocab/content&gt;.

The current URI for the corresponding meta-schema is:

[https://json-schema.org/draft/2020-12/meta/content](https://json-schema.org/draft/2020-12/meta/content).

## Implementation Requirements

Due to security and performance concerns, as well as the open-ended nature of
possible content types, implementations MUST NOT automatically decode, parse,
and/or validate the string contents by default.  This additionally supports
the use case of embedded documents intended for processing by a different
consumer than that which processed the containing document.

All keywords in this section apply only to strings, and have no
effect on other data types.

Implementations MAY offer the ability to decode, parse, and/or validate
the string contents automatically.  However, it MUST NOT perform these
operations by default, and MUST provide the validation result of each
string-encoded document separately from the enclosing document.  This
process SHOULD be equivalent to fully evaluating the input against
the original schema, followed by using the annotations to decode, parse,
and/or validate each string-encoded document.

See also the [Security Considerations](#security)
sections for possible vulnerabilities introduced by automatically
processing inputs according to these keywords.


## "contentEncoding"

If the input value is a string, this property defines that the string
SHOULD be interpreted as encoded binary data and decoded using the encoding
named by this property.

Possible values indicating base 16, 32, and 64 encodings with several
variations are listed in {{!RFC4648}}.  Additionally,
sections 6.7 and 6.8 of {{!RFC2045}} provide
encodings used in MIME. This keyword is derived from MIME's
Content-Transfer-Encoding header, which was designed to map binary data
into ASCII characters.  It is not related to HTTP's Content-Encoding header,
which is used to encode (e.g. compress or encrypt)
the content of HTTP request and responses.

As "base64" is defined in both RFCs, the definition
from RFC 4648 SHOULD be assumed unless the string is specifically intended
for use in a MIME context.  Note that all of these encodings result in
strings consisting only of 7-bit ASCII characters.  Therefore, this keyword
has no meaning for strings containing characters outside of that range.

If this keyword is absent, but "contentMediaType" is present, this
indicates that the encoding is the identity encoding, meaning that
no transformation was needed in order to represent the content in
a UTF-8 string.

The value of this property MUST be a string.

## "contentMediaType"

If the input value is a string, this property indicates the media type
of the contents of the string.  If "contentEncoding" is present,
this property describes the decoded string.

The value of this property MUST be a string, which MUST be a media type,
as defined by {{!RFC2046}}.

## "contentSchema"

If the input value is a string, and if "contentMediaType" is present, this
property contains a schema which describes the structure of the string.

This keyword MAY be used with any media type that can be mapped into
JSON Schema's data model.

The value of this property MUST be a valid JSON schema. It SHOULD be ignored if
"contentMediaType" is not present.

## Example

Here is an example schema, illustrating the use of "contentEncoding" and
"contentMediaType":

~~~~~~~~~~
{::include ./examples/content-base64-png.json}
~~~~~~~~~~

Instances described by this schema are expected to be strings,
and their values should be interpretable as base64-encoded PNG images.

Another example:

~~~~~~~~~~
{::include ./examples/content-html.json}
~~~~~~~~~~

Instances described by this schema are expected to be strings containing HTML,
using whatever character set the JSON string was decoded into.
Per {{!RFC8259, Section 8.1}}, outside of an entirely closed
system, this MUST be UTF-8.

This example describes a JWT that is MACed using the HMAC SHA-256
algorithm, and requires the "iss" and "exp" fields in its claim set.

~~~~~~~~~~
{::include ./examples/content-jwt.json}
~~~~~~~~~~

Note that "contentEncoding" does not appear.  While the "application/jwt"
media type makes use of base64url encoding, that is defined by the media
type, which determines how the JWT string is decoded into a list of two
JSON data structures: first the header, and then the payload.  Since the
JWT media type ensures that the JWT can be represented in a JSON string,
there is no need for further encoding or decoding.

# Vocabulary for Basic Meta-Data Annotations {#metadata}

These general-purpose annotation keywords provide commonly used information
for documentation and user interface display purposes.  They are not intended
to form a comprehensive set of features.  Rather, additional vocabularies
can be defined for more complex annotation-based applications.

Meta-schemas that do not use "$vocabulary" SHOULD be considered to
require this vocabulary as if its URI were present with a value of true.

The current URI for this vocabulary, known as the Meta-Data vocabulary, is:

&lt;https://json-schema.org/draft/2020-12/vocab/meta-data&gt;.

The current URI for the corresponding meta-schema is:

[https://json-schema.org/draft/2020-12/meta/meta-data](https://json-schema.org/draft/2020-12/meta/meta-data).

## "title" and "description"

The value of both of these keywords MUST be a string.

Both of these keywords can be used to decorate a user interface with
information about the data produced by this user interface. A title will
preferably be short, whereas a description will provide explanation about
the purpose of the instance described by this schema.

### "title" and "description" example {#title-example}

Consider the following schema, which has one "title" and two "description"
keywords, one in a referenced schema and one beside the reference:

~~~~~~~~~~
{::include ./examples/description.json}
~~~~~~~~~~

Given the instance:

~~~ json
{
  "editor": "someone"
}
~~~

While the exact structure depends on the selected output format ({{output}}),
the following information would be included (recall that the root
JSON Pointer is an empty string):

| keyword | input pointer | evaluation path | annotation value |
| --- | --- | --- | --- |
| "title" | "" | "" | "Change Record" |
| "description" | "/editor" | "/properties/editor" | "The user who made the change." |
| "description" | "/editor" | "/properties/editor/$ref" | "A username identifying an account." |
{: title="Annotation information" }

There is one "title" applied to the instance root from the
evaluation root.  There are two "descriptions", and given
the presence or absence of "$ref" in the evaluation path,
we can tell that "A username identifying an account." comes
from a re-usable schema, while "The user who made the change."
comes from the schema where that re-usable schema is used.

The consuming application is expected to use this information to
decide whether or how to use each annotation, based on its knowledge
of the schema's design conventions.  This specification does not define
semantics for the different evaluation paths.

Note that "$comment" ({{comment}}) does not appear in the output table
as it is not an annotation; this is the main distinction between "$comment"
and "description".

## "default"

There are no restrictions placed on the value of this keyword.

This keyword can be used to supply a default JSON value associated with a
particular schema. It is RECOMMENDED that a default value be an instance of
the associated schema.

Because annotations can only appear in output if they are attached to
a location that exists, this keyword's annotation behavior is only useful
for use cases such as determining whether the value provided matches
the default.

This keyword is most commonly used by applications outside of the scope
of this specification, such as generating documentation or web forms
from schemas.

For an example of "default", see the "quantity" property in the
"multipleOf" example above in {{multipleOf}}.

## "deprecated"

The value of this keyword MUST be a boolean.  When multiple occurrences
of this keyword are applicable to a single sub-instance, applications
SHOULD consider the instance location to be deprecated if any occurrence
specifies a true value.

If "deprecated" has a value of boolean true, it indicates that applications
SHOULD refrain from usage of the declared property. It MAY mean the property
is going to be removed in the future.

A root schema containing "deprecated" with a value of true indicates that
the entire resource being described MAY be removed in the future.

The "deprecated" keyword applies to each instance location to which the
schema object containing the keyword successfully applies.  This can
result in scenarios where every array item or object property
is deprecated even though the containing array or object is not.

Omitting this keyword has the same behavior as a value of false.

## "readOnly" and "writeOnly"

The value of these keywords MUST be a boolean.  When multiple occurrences
of these keywords are applicable to a single sub-instance, the resulting
behavior SHOULD be as for a true value if any occurrence specifies a true value,
and SHOULD be as for a false value otherwise.

If "readOnly" has a value of boolean true, it indicates that the value
of the instance is managed exclusively by the owning authority, and
attempts by an application to modify the value of this property are
expected to be ignored or rejected by that owning authority.

An instance document that is marked as "readOnly" for the entire document
MAY be ignored if sent to the owning authority, or MAY result in an
error, at the authority's discretion.

If "writeOnly" has a value of boolean true, it indicates that the value
is never present when the instance is retrieved from the owning authority.
It can be present when sent to the owning authority to update or create
the document (or the resource it represents), but it will not be included
in any updated or newly created version of the instance.

An instance document that is marked as "writeOnly" for the entire document
MAY be returned as a blank document of some sort, or MAY produce an error
upon retrieval, or have the retrieval request ignored, at the authority's
discretion.

For example, "readOnly" would be used to mark a database-generated serial
number as read-only, while "writeOnly" would be used to mark a password
input field.

These keywords can be used to assist in user interface instance generation.
In particular, an application MAY choose to use a widget that hides
input values as they are typed for write-only fields.

Omitting these keywords has the same behavior as values of false.

### "readOnly" and "writeOnly" example

In the following example of a read/write API accepting and producing
JSON representations of resources, "username" is a field meant for display
and cannot be changed, while "password" cannot be retrieved for display
but can be set to a new value.

~~~~~~~~~~
{::include ./examples/readonly-writeonly.json}
~~~~~~~~~~

When the above schema evaluates the following input:

~~~ json
{
  "username": "xyz",
  "password": "123"
}
~~~

two annotation output units would be produced:

~~~ json
{
  "keywordLocation": "/properties/username/readOnly",
  "absoluteKeywordLocation":
    "https://example.com/schema#/properties/username/readOnly",
  "instanceLocation": "/username",
  "annotation": true
}
~~~

~~~ json
{
  "keywordLocation": "/properties/password/writeOnly",
  "absoluteKeywordLocation":
    "https://example.com/schema#/properties/password/writeOnly",
  "instanceLocation": "/password",
  "annotation": true
}
~~~

These annotations are used for context-dependent validation,
which is performed by the application that invoked schema evaluation.

The API's behavior when sent a readonly field in a write request or
a write-only field in a read request is out of scope of this document.
This illustrates how the API server can use the schema to trigger
whatever that behavior is, rather than hard-code read-only and
write-only flags or find a custom data-oriented solution.

## "examples"

The value of this keyword MUST be an array.
There are no restrictions placed on the values within the array.

This keyword can be used to provide sample JSON values associated with a
particular schema, for the purpose of illustrating usage.  It is
RECOMMENDED that these values be instances of the associated schema.

Because annotations can only appear in output if they are attached to
a location that exists, this keyword's annotation behavior is only useful
for use cases such as determining whether the value provided matches one
of the examples.

This keyword is most commonly used by applications outside of the scope
of this specification, such as generating documentation or web forms
from schemas.


# Loading and Processing Schemas {#loading-and-processing}

## Loading a Schema

### Initial Base URI {#initial-base}

{{!RFC3986, Section 5.1}} defines how to determine the
default base URI of a document.

Informatively, the initial base URI of a schema is the URI at which it was
found, whether that was a network location, a local filesystem, or any other
situation identifiable by a URI of any known scheme.

If a schema document defines no explicit base URI with "$id"
(embedded in content), the base URI is that determined per
{{!RFC3986, Section 5}}.

If no source is known, or no URI scheme is known for the source, a suitable
implementation-specific default URI MAY be used as described in
{{!RFC3986, Section 5.1.4}}.  It is RECOMMENDED
that implementations document any default base URI that they assume.

If a schema object is embedded in a document of another media type, then
the initial base URI is determined according to the rules of that
media type.

Unless the "$id" keyword described in an earlier section is present in the
root schema, this base URI SHOULD be considered the canonical URI of the
schema document's root schema resource.

### Loading a referenced schema {#loading-schemas}

Although it's impossible to cover all use cases, we start by assuming
that an implementation given a schema with references to other schemas
not in the same document can be given instructions about those other
documents, and the implementation therefore SHOULD NOT automatically
dereference network locations or search the network for schemas not
already loaded in.

What should implementations do when the referenced schema is not known?
The implementation could have error messages, flags or UX to explicitly
get instructions to fetch a schema or to signal that it should be
configured differently.  The examples
from HTTP of same-origin policies would seem relevant here too, but
such a feature has not yet been defined for JSON Schema.

Some use cases may involve schema definitions that regularly are extended or
updated by reference.  For example, a service hosting an evolving API might
include documentation and requirements via JSON schemas,
and the schemas might be intended for
dynamic fetching and inclusion of sub-schemas, so placing an absolute
requirement of pre-loading schema documents is not feasible.

When schemas are downloaded,
for example by a generic user-agent that does not know until runtime which schemas to download,
see [Usage for Hypermedia](#hypermedia).

Implementations SHOULD be able to associate arbitrary URIs with an arbitrary
schema and/or automatically associate a schema's "$id"-given URI, depending
on the trust that the implementation has in the schema.  Such URIs and schemas
can be supplied to an implementation prior to processing instances, or may
be noted within a schema document as it is processed, producing associations
as shown in {{id-examples}}.

A schema MAY (and likely will) have multiple URIs, but there is no way for a
URI to identify more than one schema. When multiple schemas try to identify
as the same URI, an implementation SHOULD raise an error condition.

### Detecting a Meta-Schema

Implementations MUST recognize a schema as a meta-schema if it
is being examined because it was identified as such by another
schema's "$schema" keyword.  This means that a single schema
document might sometimes be considered a regular schema, and
other times be considered a meta-schema.

In the case of examining a schema which is its own meta-schema,
when an implementation begins processing it as a regular schema,
it is processed under those rules.  However, when loaded a second
time as a result of checking its own "$schema" value, it is treated
as a meta-schema.  So the same document is processed both ways in
the course of one session.

Implementations MAY allow a schema to be explicitly passed as a meta-schema,
for implementation-specific purposes, such as pre-loading a commonly
used meta-schema and checking its vocabulary support requirements
up front.  Meta-schema authors MUST NOT expect such features to be
interoperable across implementations.

## Dereferencing

Schemas can be identified by any URI that has been given to them, including
a JSON Pointer or their URI given directly by "$id".  In all cases,
dereferencing a "$ref" reference involves first resolving its value as a
URI reference against the current base URI per
{{!RFC3986}}.

If the resulting URI identifies a schema within the current document, or
within another schema document that has been made available to the implementation,
then that schema SHOULD be used automatically.

For example, consider this schema:

~~~~~~~~~~
{::include ./examples/dereferencing-example.json}
~~~~~~~~~~

In this example, when an implementation encounters the &lt;#/$defs/single&gt; schema,
it resolves the "$anchor" value as a fragment name against the current
base URI to form &lt;https://example.net/root.json#item&gt;.

When an implementation then looks inside the &lt;#/items&gt; schema, it
encounters the &lt;#item&gt; reference, and resolves this to
&lt;https://example.net/root.json#item&gt;, which it has seen defined in
this same document and can therefore use automatically.

When an implementation encounters the reference to "other.json", it resolves
this to &lt;https://example.net/other.json&gt;, which is not defined in this
document.  If a schema with that identifier has otherwise been supplied to
the implementation, it can also be used automatically.

### Relative References {#relative-refs}

Many hypermedia contexts (like HTML) make use of full URIs, anchors/names, and
*relative references* ({{RFC3986, Section 5.1}}).
In JSON Schema, different contexts and use cases may make any
of these three approaches the most convenient and least brittle; but relative
references do require the most care in implementations.

A fully conformant implementation MUST handle relative references, with the
following guidance hopefully
keeping implementation logic and overhead to a reasonable level.
A schema's $id acts as a base URI (see {{!RFC3986, Section 5.1.1}}) for
relative references within the schema.

In accordance with {{!RFC3986, Section 5.1.2}}
regarding encapsulating entities, if an "$id" in a subschema is a relative
reference, the base URI for resolving that reference is the URI of
the parent schema resource.

If no parent schema object explicitly identifies itself as a resource
with "$id", the base URI is that of the entire document, as established
by the steps given in {{initial-base}}.


### JSON Pointer fragments and embedded schema resources {#embedded}

JSON Pointer URI fragments are constructed based on the structure
of the schema document, allowing an embedded schema resource and its subschemas
to be identified by JSON Pointer fragments relative to either its own
canonical URI, or relative to any containing resource's URI.

Conceptually, a set of linked schema resources should behave
identically whether each resource is a separate document connected with
[schema references](#refs), or is structured as
a single document with one or more schema resources embedded as
subschemas.

Since URIs involving JSON Pointer fragments relative to the parent
schema resource's URI cease to be valid when the embedded schema
is moved to a separate document and referenced, applications and schemas
SHOULD NOT use such URIs to identify embedded schema resources or
locations within them.

Consider the following schema document that contains another
schema resource embedded within it:

~~~~~~~~~~
{::include ./examples/embedded-resource.json}
~~~~~~~~~~

The URI "https://example.com/foo#/items" points to the "items" schema,
which is an embedded resource.  The canonical URI of that schema
resource, however, is "https://example.com/bar".

For the "additionalProperties" schema within that embedded resource,
the URI "https://example.com/foo#/items/additionalProperties" points
to the correct object, but that object's URI relative to its resource's
canonical URI is "https://example.com/bar#/additionalProperties".

Now consider the following two schema resources linked by reference
using a URI value for "$ref":

~~~~~~~~~~
{::include ./examples/split-resource-foo.json}
~~~~~~~~~~

~~~~~~~~~~
{::include ./examples/split-resource-bar.json}
~~~~~~~~~~

Here we see that "https://example.com/bar#/additionalProperties",
using a JSON Pointer fragment appended to the canonical URI of
the "bar" schema resource, is still valid, while
"https://example.com/foo#/items/additionalProperties", which relied
on a JSON Pointer fragment appended to the canonical URI of the
"foo" schema resource, no longer resolves to anything.

Note also that "https://example.com/foo#/items" is valid in both
arrangements, but resolves to a different value.  This URI ends up
functioning similarly to a retrieval URI for a resource.  While this URI
is valid, it is more robust to use the "$id" of the embedded or referenced
resource unless it is specifically desired to identify the object containing
the "$ref" in the second (non-embedded) arrangement.

Schema authors SHOULD NOT rely on URIs that use a base other than the
resource's canonical URI.  Implementations may not support them, and
non-canonical URIs can also be more fragile in the face of refactoring.

Further examples of such non-canonical URI construction, as well as
the appropriate canonical URI-based fragments to use instead,
are provided in {{id-examples}}.

## Compound Documents

A Compound Schema Document (sometimes called a "bundled" schema)
has multiple embedded JSON Schema Resources bundled into the same document to
ease transportation. This kind of schema is recognizable by the presence of "$id" outside
of the document root, since "$id" in a subschema indicates an embedded
schema resource.

Each embedded Schema Resource MUST be treated as an individual Schema Resource, following standard
schema loading and processing requirements, including determining vocabulary support.

### Bundling

The bundling process for creating a Compound Schema Document is defined as taking
references (such as "$ref") to an external Schema Resource and embedding the referenced
Schema Resources within the referring document. Bundling SHOULD be done in such a way that
all URIs (used for referencing) in the base document and any referenced/embedded
documents do not require altering.

Each embedded JSON Schema Resource MUST identify itself with a URI using the "$id" keyword,
and SHOULD make use of the "$schema" keyword to identify the dialect it is using, in the root of the
schema resource. It is RECOMMENDED that the URI identifier value of "$id" be an absolute URI.

When the Schema Resource referenced by a by-reference applicator is bundled, it is RECOMMENDED that
the Schema Resource be located as a value of a "$defs" object at the containing schema's root.
The key of the "$defs" for the now embedded Schema Resource MAY be the "$id" of the bundled schema
or some other form of application defined unique identifier (such as a UUID). This key is not
intended to be referenced in JSON Schema, but may be used by an application to aid the
bundling process.

A Schema Resource MAY be embedded in a location other than "$defs" where the location is defined
as a schema value.

A Bundled Schema Resource MUST NOT be bundled by replacing the schema object from which it was
referenced, or by wrapping the Schema Resource in other applicator keywords.

In order to produce identical output, references in the containing schema document to the
previously external Schema Resources MUST NOT be changed, and now resolve to a schema using the
"$id" of an embedded Schema Resource. Such identical output includes validation evaluation and URIs
or paths used in resulting annotations or errors.

While the bundling process will often be the main method for creating a Compound Schema Document,
it is also possible and expected that some will be created by hand, potentially without individual
Schema Resources existing on their own previously.

### Differing and Default Dialects

When multiple schema resources are present in a single document,
schema resources which do not define with which dialect they should be processed
MUST be processed with the same dialect as the enclosing resource.

Since any schema that can be referenced can also be embedded, embedded schema resources MAY
specify different processing dialects using the "$schema" values from their enclosing resource.

### Validating

Given that a Compound Schema Document may have embedded resources which identify as using different
dialects, these documents SHOULD NOT be validated by applying a meta-schema
to the Compound Schema Document as an instance. It is RECOMMENDED that an alternate
validation process be provided in order to validate Schema Documents. Each Schema Resource
SHOULD be separately validated against its associated meta-schema.

A Compound Schema Document in which all embedded resources identify as using the same
dialect, or in which "$schema" is omitted and therefore defaults to that of the enclosing resource,
MAY be validated by applying the appropriate meta-schema.

## Caveats

### Guarding Against Infinite Recursion

A schema MUST NOT be run into an infinite loop evaluating input. For
example, if two schemas "#alice" and "#bob" both have an "allOf" property
that refers to the other, a naive implementation might get stuck in an infinite
recursive loop trying to validate the input.  Schemas SHOULD NOT make
use of infinite recursive nesting like this; the behavior is undefined.

### Duplicate resources and anchors

The effect of specifying the same fragment name multiple times within
the same resource, using any combination of "$anchor" and/or
"$dynamicAnchor", or of specifying the same URI for multiple resources
within the same document, is undefined.  Implementations MAY
raise an error if such usage is detected.

### References to Possible Non-Schemas {#non-schemas}

Subschema objects (or booleans) are recognized by their use with known
applicator keywords or with location-reserving keywords such as
["$defs"](#defs) that take one or more subschemas
as a value.  These keywords may be "$defs" and the standard applicators
from this document, or extension keywords from a known vocabulary, or
implementation-specific custom keywords.

Multi-level structures of unknown keywords are capable of introducing
nested subschemas, which would be subject to the processing rules for
"$id".  Therefore, having a reference target in such an unrecognized
structure cannot be reliably implemented, and the resulting behavior
is undefined.  Similarly, a reference target under a known keyword,
for which the value is known not to be a schema, results in undefined
behavior in order to avoid burdening implementations with the need
to detect such targets.  See {{security}} for the security implications
of blindly interpreting targets as schemas.

Note that single-level custom keywords with identical syntax and
semantics to "$defs" do not allow for any intervening "$id" keywords,
and therefore will behave correctly under implementations that attempt
to use any reference target as a schema.  However, this behavior is
implementation-specific and MUST NOT be relied upon for interoperability.

## RESTful / Hypermedia Schema References {#hypermedia}

JSON and JSON schemas are not always used for HTTP
resources or other hypermedia resources, and
the rest of this document assumes no one protocol, nor does it even assume
network access.  However since HTTP resources in JSON with JSON Schemas
to describe them are pretty common in Web APIs, this section
describes how to process JSON texts in a more RESTful
manner when using protocols that support media types and
Web linking ({{?RFC8288}}).

### Linking to a Schema

It is RECOMMENDED that instances described by a schema provide a link to
a downloadable JSON Schema using the link relation "describedby", as defined by
Linked Data Protocol 1.0, ({{LDP}}) Section 8.1.

In HTTP, such links can be attached to any response using the
Link header ({{!RFC8288}}). An example of such a header would be:

~~~
        Link: <https://example.com/my-hyper-schema>; rel="describedby"
~~~

### Usage Over HTTP

When used for hypermedia systems over a network,
HTTP ({{?RFC9110}}) is frequently the protocol of choice for
distributing schemas. Misbehaving clients can pose problems for server
maintainers if they pull a schema over the network more frequently than
necessary, when it's instead possible to cache a schema for a long period of
time.

HTTP servers SHOULD set long-lived caching headers on JSON Schemas.
HTTP clients SHOULD observe caching headers and not re-request documents within
their freshness period.
Distributed systems SHOULD make use of a shared cache and/or caching proxy.

Clients SHOULD set or prepend a User-Agent header specific to the JSON Schema
implementation or software product. Since symbols are listed in decreasing order
of significance, the JSON Schema library name/version should precede the more
generic HTTP library name (if any). For example:

~~~
        User-Agent: product-name/5.4.1 so-cool-json-schema/1.0.2 curl/7.43.0
~~~

Clients SHOULD be able to make requests with a "From" header so that server
operators can contact the owner of a potentially misbehaving script.



# Keyword Behaviors {#keyword-behaviors}

JSON Schema keywords fall into several general behavior categories.
Assertions validate that an instance satisfies constraints, producing
a boolean result.  Annotations attach information that applications
may use in any way they see fit.
Applicators apply subschemas to parts of input and combine
their results.

Extension keywords SHOULD stay within these categories, keeping in mind
that annotations in particular are extremely flexible.  Complex behavior
is usually better delegated to applications on the basis of annotation
data than implemented directly as schema keywords.  However, extension
keywords MAY define other behaviors for specialized purposes.

Evaluating an input against a schema involves processing all of the
keywords in the schema against the appropriate locations within the input.
Typically, applicator keywords are processed until a schema object with no
applicators (and therefore no subschemas) is reached.  The appropriate
location in the input is evaluated against the assertion and
annotation keywords in the schema object.

The validation result of a schema object containing keywords MUST
be the logical AND of the validation results of its keywords.
The interactions of keyword and schema results with annotations,
errors, and keyword dependencies are defined by {{relevance}}, while the
relationship of subschema results to the results of the applicator
keyword that applied them is described by {{applicators}}.

Evaluation of a parent schema object can complete once all of its
subschemas have been evaluated, although in some circumstances evaluation
may be short-circuited due to assertion results.  Implementations MAY
short-circuit evaluation if analysis of the schema at load time shows that
no annotation production or keyword dependency communication could be
impacted, **and** if the runtime configuration does not request "verbose"
output ({{verbose}}).


## Lexical Scope and Dynamic Scope {#scopes}

While most JSON Schema keywords can be evaluated on their own,
or at most need to take into account the values or results of
adjacent keywords in the same schema object, a few have more
complex behavior.

The lexical scope of a keyword is determined by the nested JSON
data structure of objects and arrays.  The largest such scope
is an entire schema document.  The smallest scope is a single
schema object with no subschemas.

Other keywords may take into account the dynamic scope that
exists during the evaluation of a schema, typically together
with an input document.
The outermost dynamic scope is the schema object at
which processing begins, even if it is not a schema resource root.
The path from this root schema to any particular keyword (that
includes any "$ref" and "$dynamicRef" keywords that may have
been resolved) is considered the keyword's "evaluation path."

A dynamic scope consists of a schema evaluation (at a particular
evaluation path), which for non-empty schema objects contains one
or more immediate keyword sub-evaluations.  A dynamic scope's subscopes
are the result of applicator keyword subschema evaluations, which
are considered sub-evaluations of the applicator keyword evaluation.
The sub-evaluation and parent evaluation relationships are transitive.

Lexical and dynamic scopes align until a reference keyword
is encountered.  While following the reference keyword moves processing
from one lexical scope into a different one, from the perspective
of dynamic scope, following a reference is no different from descending
into a subschema present as a value.  A keyword on the far side of
that reference that resolves information through the dynamic scope
will consider the originating side of the reference to be their
dynamic parent, rather than examining the local lexically enclosing parent.

The concept of dynamic scope should be considered an advanced feature
and used with caution when defining extension keywords.

## Keyword output relevance {#relevance}

In addition to accepting or rejecting the instance as the validation result,
each keyword evaluation can produce output in the form of an annotation
(on acceptance) or an error (on rejection), as well as information that is
used to implement keyword dependencies.

Whether this produced output appears in actual streamed or finalized output,
and whether dependency information is usable by a depending keyword,
is determined by the producing keyword evaluation's relevance, and in
the case of output, the output configuration.

Relevance is a function of a keyword's validation result as it compares
to the validation results of its parent evaluations:

* All keyword evaluations are initially considered to be relevant
* A schema object evaluation that rejects the input MUST cause all
  keyword sub-evaluations that accepted the input to become irrelevant
* A keyword that accepts the input MUST cause all keyword sub-evaluations
  that rejected the input to become irrelevant
* A schema object that accepts the input MUST NOT impact relevance
* A keyword object that rejects the input has no necessary effect on
  relevance, but will cause its parent schema evaluation to reject,
  triggering the appropriate relevancy transitions
* Once a keyword evaluation becomes irrelevant, it MUST NOT ever
  subsequently be deemed relevant.

Annotations and errors MUST only be included in output if the output
configuration includes them; note that only "verbose" ({{verbose}})
output formats include irrelevant output.

Dependency information MUST only be used from evaluations considered
to be relevant at the time of the depending keyword's evaluation,
regardless of output choice.

## Keyword Interactions

Keywords MAY be defined with a partial value, such as a URI-reference,
which must be resolved against another value, such as another
URI-reference or a full URI, which is found through the lexical
structure of the structured document.  The "$id", "$ref", and
"$dynamicRef" core keywords, and the "base" JSON Hyper-Schema
keyword, are examples of this sort of behavior.

Note that some keywords, such as "$schema", apply to the lexical
scope of the entire schema resource, and therefore MUST only
appear in a schema resource's root schema.

A keyword MAY depend on the value or outcome of other keywords
within the same dynamic scopes or its successful subscopes.

No constraints are placed on the mechanism of communication
within implementations.

Interactions within the same dynamic scope that depend only
on adjacent keyword values SHOULD be determined statically.
Other interactions, including all those involving dynamic
subscopes, are expected to be handled as runtime communication.

Note that dependencies involving either dynamic subscopes
or evaluation of adjacent keywords impose an ordering
on keyword evaluation.
Such keywords MUST NOT result in a circular dependency.
Keywords MAY modify their behavior based on the presence or absence
of another keyword in the same
[schema object](#schema-document).

Keywords MUST NOT define interactions outside of these mechanisms.

## Default Behaviors

A missing keyword MUST NOT produce a false assertion result, MUST
NOT produce annotation results, and MUST NOT cause any other schema
to be evaluated as part of its own behavioral definition.
However, given that missing keywords do not contribute annotations,
the lack of annotation results may indirectly change the behavior
of other keywords.

In some cases, the missing keyword assertion behavior of a keyword is
identical to that produced by a certain value, and keyword definitions
SHOULD note such values where known.  However, even if the value which
produces the default behavior would produce annotation results if
present, the default behavior still MUST NOT result in annotations.

## Handling unrecognized or unsupported keywords {#unrecognized}

Implementations SHOULD treat keywords they do not recognize, or that
they recognize but do not support, as annotations, where the value of
the keyword is the value of the annotation.  Whether an implementation
produces these annotations or not, they MUST otherwise ignore the keywords.

## Identifiers

Identifiers define URIs for a schema, or affect how such URIs are
resolved in [schema references](#refs), or both.
The Core vocabulary defined in this document defines several
identifying keywords, most notably "$id".

Canonical schema URIs MUST NOT change while processing an input, but
keywords that affect URI-reference resolution MAY have behavior that
is only fully determined at runtime.

While custom identifier keywords are possible, vocabulary designers should
take care not to disrupt the functioning of core keywords. For example,
the "$dynamicAnchor" keyword in this specification limits its URI resolution
effects to the matching "$dynamicRef" keyword, leaving the behavior
of "$ref" undisturbed.

## Applicators

Applicators allow for building more complex schemas than can be accomplished
with a single schema object.  Evaluation of an input against a
[schema document](#schema-document) begins by applying
the [root schema](#root) to the complete input
document.  From there, keywords known as applicators are used to determine
which additional schemas are applied.  Such schemas may be applied in-place
to the current location, or to a child location.

The schemas to be applied may be present as subschemas comprising all or
part of the keyword's value.  Alternatively, an applicator may refer to
a schema elsewhere in the same schema document, or in a different one.
The mechanism for identifying such referenced schemas is defined by the
keyword.

Applicator keywords also define how subschema or referenced schema
boolean [assertion](#assertions)
results are modified and/or combined to produce the boolean result
of the applicator.  Applicators MAY apply any boolean logic operation
to the assertion results of subschemas, but MUST NOT introduce new
assertion conditions of their own.

### Referenced and Referencing Schemas

As noted in {{applicators}}, an applicator keyword may
refer to a schema to be applied, rather than including it as a
subschema in the applicator's value.  In such situations, the
schema being applied is known as the referenced schema, while
the schema containing the applicator keyword is the referencing schema.

While root schemas and subschemas are static concepts based on a
schema's position within a schema document, referenced and referencing
schemas are dynamic.  Different pairs of schemas may find themselves
in various referenced and referencing arrangements during the evaluation
of input against a schema.

For some by-reference applicators, such as
["$ref"](#refs), the referenced schema can be determined
by static analysis of the schema document's lexical scope.  Others,
such as "$dynamicRef" (with "$dynamicAnchor"), may make use of dynamic
scoping, and therefore only be resolvable in the process of evaluating
an input with the schema.

## Assertions

JSON Schema can be used to assert constraints on a JSON value, which
either passes or fails the assertions.  This approach can be used to validate
conformance with the constraints, or document what is needed to satisfy them.

JSON Schema implementations produce a single boolean result when evaluating
an input against schema assertions.

An input can only fail an assertion that is present in the schema.

### Assertions and Input Primitive Types

Most assertions only constrain values within a certain
primitive type.  When the type of the input is not of the type
targeted by the keyword, the input is considered to conform
to the assertion.

For example, the "maxLength" keyword from the validation vocabulary
({{validation-keywords}}) will only restrict certain strings
(that are too long) from being valid.  If the input is a number,
boolean, null, array, or object, then it is accepted by this assertion.

This behavior allows keywords to be used more easily with inputs
that can be of multiple primitive types.  The validation
vocabulary also includes a "type" keyword which can independently
restrict the input to one or more primitive types.  This allows
for a concise expression of use cases such as a function that might
return either a string of a certain length or a null value:

~~~~~~~~~~
{::include ./examples/type-string-or-null.json}
~~~~~~~~~~

If "maxLength" also restricted the input type to be a string,
then this would be substantially more cumbersome to express because
the example as written would not actually allow null values.
Each keyword is evaluated separately unless explicitly specified
otherwise, so if "maxLength" restricted the input to strings,
then including "null" in "type" would not have any useful effect.

## Annotations

JSON Schema can annotate an instance with information, whenever the instance
validates against the schema object containing the annotation, and all of its
parent schema objects.  The annotation value produced by each annotation
keyword MUST be the keyword's value.

Annotations are attached to specific locations in an instance.
Since many subschemas can be applied to any single
location, applications may need to decide how to handle differing
annotation values being attached to the same instance location by
the same schema keyword in different schema objects.

Unlike assertion results, annotation data can take a wide variety of forms,
which are provided to applications to use as they see fit.  JSON Schema
implementations are not expected to make use of the produced annotations
on behalf of applications.

While "short-circuit" evaluation is possible for assertions, producing
annotations requires examining all schemas that apply to an instance
location, even if they cannot change the overall assertion result.
The only exception is that subschemas of a schema object that has
failed validation MAY be skipped, as annotations are not retained
for failing schemas.

### Producing Annotations

Annotations are produced by keywords that explicitly define
annotation-producing behavior.  Note that boolean schemas cannot
produce annotations as they do not make use of keywords.

See {{relevance}} for conditions under which annotations
appear in output, and how they are managed throughout the
evaluation process.

A produced annotation MUST include the following information:

* The name of the keyword that produces the annotation
* The instance location to which it is attached, as a JSON Pointer
* The schema location path, indicating how reference keywords
  such as "$ref" were followed to reach the absolute schema location.
* The absolute schema location of the attaching keyword, as a URI.
  This MAY be omitted if it is the same as the schema location path
  from above.
* The attached value

## Reserved Locations

A final category of keywords simply reserve a location to hold re-usable
components or data of interest to schema authors that is not suitable
for re-use.  These keywords do not affect validation or annotation results.
Their purpose in the core vocabulary is to ensure that locations are
available for certain purposes and will not be redefined by extension
keywords.

While these keywords do not directly affect results, as explained in
{{non-schemas}} unrecognized
extension keywords that reserve locations for re-usable schemas may have
undesirable interactions with references in certain circumstances.

## Loading Input Data

While none of the vocabularies defined as part of this or the associated documents
define a keyword which may target and/or load input data, it is possible that
other vocabularies may wish to do so.

Keywords MAY be defined to use JSON Pointers or Relative JSON Pointers to examine
parts of an input outside the current evaluation location.

Keywords that allow adjusting the location using a Relative JSON Pointer SHOULD
default to using the current location if a default is desirable.

# Output Formatting {#output}

JSON Schema is defined to be platform-independent.  As such, to increase compatibility
across platforms, implementations MUST conform to a standard validation output
format.  This section describes the minimum requirements that consumers will need to
properly interpret validation results.

## Format

JSON Schema output is defined using the JSON Schema data model.
Implementations MAY deviate from this as supported by their
specific languages and platforms, however it is RECOMMENDED that the output be
convertible to the JSON format defined herein via serialization or other means.

## Output Formats

This specification defines four output formats.  See the "Output Structure"
section for the requirements of each format.

* Flag - A boolean which simply indicates the overall validation result
  with no further details.
* Basic - Provides validation information in a flat list structure.
* Detailed - Provides validation information in a condensed hierarchical
  structure based on the structure of the schema.
* Verbose - Provides validation information in an uncondensed hierarchical
  structure that matches the exact structure of the schema.

An implementation SHOULD provide at least one of the "flag", "basic", or "detailed"
format and MAY provide the "verbose" format.  If it provides one or more of the
"detailed" or "verbose" formats, it MUST also provide the "flag" format.
Implementations SHOULD specify in their documentation which formats they support.

## Minimum Information

Beyond the simplistic "flag" output, additional information is useful to aid in
debugging a schema or input.  Each sub-result SHOULD contain the information
contained within this section at a minimum.

A single object that contains all of these components is considered an
output unit.

Implementations MAY elect to provide additional information.

### Keyword Relative Location

The relative location of the validating keyword that follows the evaluation
path.  The value MUST be expressed as a JSON Pointer, and it MUST include
any by-reference applicators such as "$ref" or "$dynamicRef".

~~~
/properties/width/$ref/minimum
~~~

Note that this pointer may not be resolvable by the normal JSON Pointer process
due to the inclusion of these by-reference applicator keywords.

The JSON key for this information is "keywordLocation".

### Keyword Absolute Location

The absolute, dereferenced location of the validating keyword (where "absolute"
is used in a different sense than the "absolute-URI" terminology from RFC3986, in that
the definition does not exclude fragments).  The value MUST
be expressed as a full URI using the canonical URI of the relevant schema resource
with a JSON Pointer fragment, and it MUST NOT include by-reference applicators
such as "$ref" or "$dynamicRef" as non-terminal path components.
It MAY end in such keywords if the error or annotation is for that
keyword, such as an unresolvable reference.

~~~
https://example.com/schemas/common#/$defs/count/minimum
~~~

This information MAY be omitted only if either the dynamic scope did not pass
over a reference or if the schema does not declare an absolute URI as its "$id".

The JSON key for this information is "absoluteKeywordLocation".

### Instance Location

The location of the JSON value within the instance.  The
value MUST be expressed as a JSON Pointer.

The JSON key for this information is "instanceLocation".

### Error or Annotation

The error or annotation that is produced by the validation.

For errors, the specific wording for the message is not defined by this
specification.  Implementations will need to provide this.

The JSON key for failed validations is "error"; for successful validations
it is "annotation".

### Nested Results

For the two hierarchical structures, this property will hold nested errors
and annotations.

The JSON key for nested results in failed validations is "errors"; for
successful validations it is "annotations".  Note the plural forms, as
a keyword with nested results can also have a local error or annotation.

## Output Structure {#output-structure}

The output MUST be an object containing a boolean property named "valid".  When
additional information about the result is required, the output MUST also contain
"errors" or "annotations" as described below.

* "valid" - a boolean value indicating the overall validation success or
  failure
* "errors" - the collection of errors or annotations produced by a failed
  validation
* "annotations" - the collection of errors or annotations produced by a
  successful validation

Unless otherwise specified or required for the overall output structure,
output units for irrelevant keyword evaluations ({{relevance}})
SHOULD be omitted, and annotations and errors from such evaluations
MUST be omitted.

For these examples, the following schema and input will be used.

~~~~~~~~~~
{::include ./examples/output-structure-example.json}
~~~~~~~~~~

~~~ json
[
  {
    "x": 2.5,
    "y": 1.3
  },
  {
    "x": 1,
    "z": 6.7
  }
]
~~~

This input will fail validation and produce errors, but it's trivial to deduce
examples for passing schemas that produce annotations.

Specifically, the errors it will produce are:

* The second object is missing a "y" property.
* The second object has a disallowed "z" property.
* There are only two objects, but three are required.

Note that the error message wording as depicted in these examples is not a
requirement of this specification.  Implementations SHOULD craft error messages
tailored for their audience or provide a templating mechanism that allows their
users to craft their own messages.

### Flag

In the simplest case, merely the boolean result for the "valid" property
needs to be fulfilled.

~~~ json
{
  "valid": false
}
~~~

Because no errors or annotations are returned with this format, it is
RECOMMENDED that implementations supporting short-circuiting logic
({{keyword-behaviors}}) use it to return
failure or success as soon as the outcome can be determined.

### Basic

The "Basic" structure is a flat list of output units.

~~~ json
{
  "valid": false,
  "errors": [
    {
      "keywordLocation": "",
      "instanceLocation": "",
      "error": "A subschema had errors."
    },
    {
      "keywordLocation": "/items/$ref",
      "absoluteKeywordLocation":
        "https://example.com/polygon#/$defs/point",
      "instanceLocation": "/1",
      "error": "A subschema had errors."
    },
    {
      "keywordLocation": "/items/$ref/required",
      "absoluteKeywordLocation":
        "https://example.com/polygon#/$defs/point/required",
      "instanceLocation": "/1",
      "error": "Required property 'y' not found."
    },
    {
      "keywordLocation": "/items/$ref/additionalProperties",
      "absoluteKeywordLocation":
        "https://example.com/polygon#/$defs/point/additionalProperties",
      "instanceLocation": "/1/z",
      "error": "Additional property 'z' found but was invalid."
    },
    {
      "keywordLocation": "/minItems",
      "instanceLocation": "",
      "error": "Expected at least 3 items but found 2"
    }
  ]
}
~~~

### Detailed

The "Detailed" structure is based on the schema and can be more readable
for both humans and machines.  Having the structure organized this way makes
associations between the errors more apparent.  For example, the fact that
the missing "y" property and the extra "z" property both stem from the same
location in the instance is not immediately obvious in the "Basic" structure.
In a hierarchy, the correlation is more easily identified.

The following rules govern the construction of the results object:

* All applicator keywords ("\*Of", "$ref", "if"/"then"/"else", etc.) require
  a node.
* Nodes that have no children are removed.
* Nodes that have a single child are replaced by the child.

Branch nodes do not require an error message or an annotation.

~~~ json
{
  "valid": false,
  "keywordLocation": "",
  "instanceLocation": "",
  "errors": [
    {
      "valid": false,
      "keywordLocation": "/items/$ref",
      "absoluteKeywordLocation":
        "https://example.com/polygon#/$defs/point",
      "instanceLocation": "/1",
      "errors": [
        {
          "valid": false,
          "keywordLocation": "/items/$ref/required",
          "absoluteKeywordLocation":
            "https://example.com/polygon#/$defs/point/required",
          "instanceLocation": "/1",
          "error": "Required property 'y' not found."
        },
        {
          "valid": false,
          "keywordLocation": "/items/$ref/additionalProperties",
          "absoluteKeywordLocation":
            "https://example.com/polygon#/$defs/point/additionalProperties",
          "instanceLocation": "/1/z",
          "error": "Additional property 'z' found but was invalid."
        }
      ]
    },
    {
      "valid": false,
      "keywordLocation": "/minItems",
      "instanceLocation": "",
      "error": "Expected at least 3 items but found 2"
    }
  ]
}
~~~

### Verbose

The "Verbose" structure is a fully realized hierarchy that exactly matches
that of the schema.  This structure has applications in form generation and
validation where the error's location is important.

The primary difference between this and the "Detailed" structure is that
all results are returned, including information from irrelevant ({{relevance}})
keyword evaluations.  Because of this, it
is RECOMMENDED that each node also carry a `valid` property to indicate the
validation result for that node, which can also be used to determine which
output units are relevant and which are only included because of the verbosity.

Because this output structure can be quite large, a smaller example is given
here for brevity.  The URI of the full output structure of the example above is:
[https://json-schema.org/draft/2020-12/output/verbose-example](https://json-schema.org/draft/2020-12/output/verbose-example).

schema:

~~~~~~~~~~
{::include ./examples/verbose-output-schema.json}
~~~~~~~~~~

input:

~~~ json
{
  "validProp": 5,
  "disallowedProp": "value"
}
~~~

result:

~~~ json
{
  "valid": false,
  "keywordLocation": "",
  "instanceLocation": "",
  "errors": [
    {
      "valid": true,
      "keywordLocation": "/type",
      "instanceLocation": ""
    },
    {
      "valid": true,
      "keywordLocation": "/properties",
      "instanceLocation": ""
    },
    {
      "valid": false,
      "keywordLocation": "/additionalProperties",
      "instanceLocation": "",
      "errors": [
        {
          "valid": false,
          "keywordLocation": "/additionalProperties",
          "instanceLocation": "/disallowedProp",
          "error": "Additional property 'disallowedProp' found but was invalid."
        }
      ]
    }
  ]
}
~~~

### Output validation schemas

For convenience, JSON Schema has been provided to validate output generated
by implementations.  Its URI is:
[https://json-schema.org/draft/2020-12/output/schema](https://json-schema.org/draft/2020-12/output/schema).

# Extending `format`

The format keyword ({{format-vocab}}) may be extended by registering new format attributes ({{iana-format}}).

## Custom format attributes

Save for agreement between
parties, schema authors SHALL NOT expect a peer implementation to support
custom format attributes.  See {{format-implementation}} for how
implementations handle format attributes they do not recognize.

Vocabularies do not support specifically declaring different value sets for keywords.
Due to this limitation, and the historically uneven implementation of this keyword,
it is RECOMMENDED to define additional keywords in a custom vocabulary rather than
unregistered format attributes if interoperability is desired.

## Non-string values
Format attributes in this specification are defined for string values.  New
format attributes could conceivably be defined for use with numeric values.

# Meta-schemas and Vocabularies {#meta-schemas}

A schema that itself describes a schema is called a meta-schema.
Meta-schemas are used to validate JSON Schemas.
Meta-schemas are critical for extensibility.

Meta-schemas and vocabularies together are used to inform an implementation
how to interpret a schema.  Every schema has a meta-schema, which can be declared
using the "$schema" keyword.

The meta-schema serves two purposes:

1. Declaring the vocabularies in use
    * The "$vocabulary" keyword, when it appears in a meta-schema, declares
      which vocabularies are available to be used in schemas that refer
      to that meta-schema.  Vocabularies define keyword semantics,
      as well as their general syntax.
2. Describing valid schema syntax
    * A schema MUST successfully validate against its meta-schema, which
      constrains the syntax of the available keywords.  The syntax described
      is expected to be compatible with the vocabularies declared; while
      it is possible to describe an incompatible syntax, such a meta-schema
      would be unlikely to be useful.

Meta-schema authors, beyond choosing vocabularies,
can impose additional constraints such as forbidding certain keywords, or
performing unusually strict syntactical validation, as might be done
during a development and testing cycle.

Meta-schema authoring is an advanced usage of JSON Schema, so the design of
meta-schema features emphasizes flexibility over simplicity.

## Schema Vocabularies {#vocabularies}

A schema vocabulary, or simply a vocabulary, is a set of keywords,
their syntax, and their semantics.  A vocabulary is generally organized
around a particular purpose.  Different uses of JSON Schema, such
as validation, hypermedia, or user interface generation, will
involve different sets of vocabularies.  Each vocabulary typically identifies
a meta-schema consisting only of the vocabulary's keywords.

Since vocabularies are identified by URIs in the meta-schema, generic
implementations can load extensions to support previously unknown
vocabularies.  A vocabulary URI is an identifier.  It MAY be a URL, but if
so the nature of the retrievable resource is undefined.  Vocabulary authors
MAY use the URL of the vocabulary specification, in a human-readable media
type such as text/html or text/plain, as the vocabulary URI.

A schema vocabulary can be defined by anything from an informal description
to a standards proposal, depending on the audience and interoperability
expectations.  In particular, in order to facilitate vocabulary use within
non-public organizations, a vocabulary specification need not be published
outside of its scope of use.

Keywords defined by unrecognized vocabularies are considered to be
unrecognized, with behavior governed by {{unrecognized}}.
It is not currently possible to distinguish
between unrecognized keywords that are defined in vocabularies from
those that are not part of any vocabulary.

### The `$vocabulary` keyword {#vocabulary-keyword-extended}

In a meta-schema, the $vocabulary keyword identifies the
vocabularies available for use in schemas described by that meta-schema.
It is also used to indicate whether each vocabulary is required or optional;
an implementation MUST understand the required vocabularies
in order to successfully process the schema. Together, this information forms
a dialect. Any vocabulary that is understood by the implementation MUST be
processed in a manner consistent with the semantic definitions contained
within the vocabulary.

Meta-schemas that do not use "$vocabulary" MUST be considered to require the
Core vocabulary as if its URI were present with a value of true. Meta-schemas
that do use this keyword MUST explicitly list the Core vocabulary, which MUST
have a value of true indicating that it is required.

The value of this keyword MUST be an object.  The property names in the
object MUST be absolute URIs and each URI MUST be normalized.
Each URI that appears as a property name identifies a specific set of
keywords and their semantics.

The values of the object properties MUST be booleans.
If the value is true, then implementations that do not recognize
the vocabulary MUST NOT validate any input against schemas that
declare this meta-schema with "$schema".  This does not prevent other
processing of those schemas, such as checking them against their
meta-schema.  If the value is false, implementations
that do not recognize the vocabulary SHOULD proceed with processing
such schemas.  The value has no impact if the implementation
understands the vocabulary.

The "$vocabulary" keyword SHOULD be used in the root schema of any schema
resource intended for use as a meta-schema.  It MUST NOT appear in subschemas.

The "$vocabulary" keyword MUST be ignored in schema resources that
are not being processed as a meta-schema.  This allows validating
a meta-schema M against its own meta-schema M' without requiring
the implementation to understand the vocabularies declared by M.

### Default vocabularies

If "$vocabulary" is absent, an implementation MAY determine
behavior based on the meta-schema if it is recognized from the
URI value of the referring schema's "$schema" keyword.
This is how behavior (such as Hyper-Schema usage) has been
recognized prior to the existence of vocabularies.

If the meta-schema, as referenced by the schema, is not recognized,
or is missing, then the behavior is implementation-defined.
If the implementation is built for a specific purpose,
then it SHOULD assume the use of all of the most relevant vocabularies
for that purpose.

For example, an implementation that is a validator
SHOULD assume the use of all vocabularies in this
specification.

### Non-inheritability of vocabularies

Note that the processing restrictions on "$vocabulary" mean that
meta-schemas that reference other meta-schemas using "$ref" or
similar keywords do not automatically inherit the vocabulary
declarations of those other meta-schemas (so that implementations can
find all vocabulary requirement information in one place).
All such declarations
must be repeated in the root of each schema document intended
for use as a meta-schema.  This is demonstrated in
[the example meta-schema](#example-meta-schema).

### Updates to Meta-Schema and Vocabulary URIs

Updated vocabulary and meta-schema URIs MAY be published between
specification drafts in order to correct errors.  Implementations
SHOULD consider URIs dated after this specification draft and
before the next to indicate the same syntax and semantics
as those listed here.


## Default JSON Schema Dialect {#default-dialect}

The current URI for the default JSON Schema dialect meta-schema is <eref
target="https://json-schema.org/draft/2020-12/schema"/>. For schema author
convenience, this meta-schema describes a dialect consisting of all
vocabularies defined in this specification, as well as two former keywords
which are reserved for a transitional period. Individual vocabulary and
vocabulary meta-schema URIs are given for each section in this specification.
Certain vocabularies are optional to support, which is explained in detail in
the relevant sections.


# Security Considerations {#security}

Both schemas and instances are JSON values. As such, all security considerations
defined in {{!RFC8259}} apply.

Instances and schemas are both frequently written by untrusted third parties, to
be deployed on public Internet servers. Implementations should take care that
the parsing and validating against schemas does not consume excessive system
resources. Implementations MUST NOT fall into an infinite loop.

A malicious party could cause an implementation to repeatedly produce a copy
of a very large value as an annotation.  Implementations SHOULD guard against
excessive consumption of system resources in such a scenario.

Servers MUST ensure that malicious parties cannot change the functionality of
existing schemas by uploading a schema with a pre-existing or very similar "$id".

Individual JSON Schema vocabularies are liable to also have their own security
considerations. Consult the respective specifications for more information.

Schema authors should take care with "$comment" contents, as a malicious
implementation can display them to end-users in violation of a spec, or
fail to strip them if such behavior is expected.

A malicious schema author could place executable code or other dangerous
material within a "$comment".  Implementations MUST NOT parse or otherwise
take action based on "$comment" contents.

JSON Schema validation allows the use of Regular Expressions, which have numerous
different (often incompatible) implementations.
Some implementations allow the embedding of arbitrary code, which is outside the
scope of JSON Schema and MUST NOT be permitted.
Regular expressions can often also be crafted to be extremely expensive to compute
(with so-called "catastrophic backtracking"), resulting in a denial-of-service
attack.

Implementations that support validating or otherwise evaluating input
string data based on "contentEncoding" and/or "contentMediaType" are at
risk of evaluating data in an unsafe way based on misleading information.
Applications can mitigate this risk by only performing such processing
when a relationship between the schema and input is established
(e.g., they share the same authority).

Processing a media type or encoding is subject to the security considerations
of that media type or encoding.  For example, the security considerations
Scripting Media Types ({{?RFC4329}}) apply when
processing JavaScript or ECMAScript encoded within a JSON string.

Interpreting a reference target as a schema when it is not known to be one
(see {{non-schemas}}) is analogous to fetching a schema over HTTP but receiving
a response with a Content-Type other than application/json-schema+json.  An
implementation can certainly try to interpret it as a schema, but the origin
server offered no guarantee that it actually is any such thing.  Therefore,
interpreting it as such has security implications and may produce
unpredictable results.

# Interoperability Considerations


## Programming Language Independence {#language}

JSON Schema is programming language agnostic, and supports the full range of
values described in the data model.
Be aware, however, that some languages and JSON parsers may not be able to
represent in memory the full range of values describable by JSON.

## Mathematical Integers {#integers}

Some programming languages and parsers use different internal representations
for floating point numbers than they do for integers.

For consistency, integer JSON numbers SHOULD NOT be encoded with a fractional
part.

## Regular Expressions {#regex-interop}

Keywords MAY use regular expressions to express constraints, or constrain
the input value to be a regular expression.
These regular expressions SHOULD be valid according to the regular expression
dialect described in {{ECMA262}}, Section 22.2.1.

Unless otherwise specified by a keyword, regular expressions MUST NOT be
considered to be implicitly anchored at either end.  All regular expression
keywords in this specification are un-anchored.

Regular expressions SHOULD be built with the "u" flag (or equivalent) to provide
Unicode support, or processed in such a way which provides Unicode support as
defined by ECMA-262.

Furthermore, given the high disparity in regular expression constructs support,
schema authors SHOULD limit themselves to the following regular expression
tokens:

* individual Unicode characters, as defined by the
  JSON specification ({{!RFC8259}});
* simple character classes (\[abc\]), range character classes (\[a-z\]);
* complemented character classes (\[^abc\], \[^a-z\]);
* simple quantifiers: "+" (one or more), "\*" (zero or more), "?" (zero or
  one), and their lazy versions ("+?", "\*?", "??");
* range quantifiers: "{x}" (exactly x occurrences), "{x,y}" (at least x, at
  most y, occurrences), {x,} (x occurrences or more), and their lazy
  versions;
* the beginning-of-input ("^") and end-of-input ("$") anchors;
* simple grouping ("(...)") and alternation ("\|").

Finally, implementations MUST NOT take regular expressions to be
anchored, neither at the beginning nor at the end. This means, for instance,
the pattern "es" matches "expression".

# IANA Considerations

## application/json-schema+json

The proposed MIME media type for JSON Schema is defined as follows:

* Type name: application
* Subtype name: json-schema+json
* Required parameters: N/A
* Encoding considerations: Encoding considerations are
  identical to those specified for the "application/json"
  media type.  See JSON ({{!RFC8259}}).
* Security considerations: See {{security}} above.
* Interoperability considerations: See {{language}},
  {{integers}}, and
  {{regex-interop}} above.
* Fragment identifier considerations: See {{fragments}}.
* Deprecated alias names for this type: application/schema+json
* Intended usage: COMMON

## application/schema+json

This MIME media type is registered for clarity and interoperability.
It is frequently used already, but it could also describe something
other than "JSON Schema" that is a schema language in JSON, so it is
registered as OBSOLETE in favor of application/json-schema+json
({{!RFC6838}}).

* Type name: application
* Subtype name: schema+json
* Required parameters: N/A
* Encoding considerations: Encoding considerations are
  identical to those specified for the "application/json"
  media type.  See JSON ({{!RFC8259}}).
* Security considerations: See {{security}} above.
* Interoperability considerations: See {{language}},
  {{integers}}, and
  {{regex-interop}} above.
* Fragment identifier considerations: See {{fragments}}.
* Intended usage: OBSOLETE

## application/schema-instance+json

The proposed MIME media type for JSON Schema Instances that require
a JSON Schema-specific media type is defined as follows:

* Type name: application
* Subtype name: schema-instance+json
* Required parameters: N/A
* Encoding considerations: Encoding considerations are
  identical to those specified for the "application/json"
  media type.  See JSON ({{!RFC8259}}).
* Security considerations: See {{security}} above.
* Interoperability considerations: See {{language}},
  {{integers}}, and
  {{regex-interop}} above.
* Fragment identifier considerations: See {{fragments}}.

## JSON Schema Format Attributes Registry {#iana-format}

IANA is requested to create a new registry, "JSON Schema Format
Attributes", in a new "JSON Schema" registry group.  The registry
lists the format attribute values that can be used with the "format"
keyword ({{format-vocab}}).

The registration policy is Specification Required
({{!RFC8126, Section 4.6}}).

Each registration contains:

Name:
: The format attribute, as used in the "format" keyword.  Names
  consist of lowercase ASCII letters, digits, and hyphens
  ("-"), and begin with a letter.

Input Types:
: The input types that the format attribute applies to, such as
  "string" ({{input}}).  Inputs of other types are accepted.

Description:
: A brief description of what the format attribute accepts.

Reference:
: A specification that defines the syntax the format attribute
  checks, precisely enough for independent implementations to agree.

Registering a format attribute does not change the requirements of the
Format-Assertion vocabulary ({{format-implementation}}): implementations
are required to support the format attributes defined in this
specification, and MAY support others from this registry.

### Instructions for Designated Experts

The designated experts SHOULD check that a proposed format attribute:

* checks syntax only: whether a value is accepted depends only on the
  value itself and on static data such as calendar dates generally,
  and not on external data, network lookups, or the
  current date and time;
* has a syntax definition that leaves little room for
  implementations to disagree, and that names any parts that are
  optional to check;
* has a name that is not confusingly similar to a registered name.

Experts are encouraged to ask for test cases of valid and invalid
values.

### Initial Registry Contents

IANA is requested to populate the registry with the following entries.
All of these initial format attributes have the Input Types value "string".

| Name | Description | Reference |
|---|---|---|
| date-time | A date and time with a time zone offset | {{format-date-time}} |
| date | A full calendar date | {{format-date}} |
| time | A time of day with a time zone offset | {{format-time}} |
| duration | An RFC 3339 duration | {{format-duration}} |
| email | An email address (ASCII only) | {{format-email}} |
| idn-email | An email address, allowing non-ASCII characters | {{format-idn-email}} |
| hostname | An Internet host name (ASCII only) | {{format-hostname}} |
| idn-hostname | A host name, allowing non-ASCII characters | {{format-idn-hostname}} |
| ipv4 | An IPv4 address in dotted-quad form | {{format-ipv4}} |
| ipv6 | An IPv6 address | {{format-ipv6}} |
| uri | An absolute URI | {{format-uri}} |
| uri-reference | A URI or a relative reference | {{format-uri-reference}} |
| iri | An absolute IRI, allowing non-ASCII characters | {{format-iri}} |
| iri-reference | An IRI or a relative reference | {{format-iri-reference}} |
| uuid | A UUID, without a `urn:uuid:` prefix | {{format-uuid}} |
| uri-template | A URI Template | {{format-uri-template}} |
| json-pointer | A JSON Pointer | {{format-json-pointer}} |
| relative-json-pointer | A Relative JSON Pointer | {{format-relative-json-pointer}} |
| regex | A regular expression in the ECMA-262 dialect | {{format-regex}} |
{: title="Initial contents of the JSON Schema Format Attributes registry"}

--- back

# Schema identification examples {#id-examples}

Consider the following schema, which shows "$id" being used to identify
both the root schema and various subschemas, and "$anchor" being used
to define plain name fragment identifiers.

~~~~~~~~~~
{::include ./examples/id-examples-schema.json}
~~~~~~~~~~

The schemas at the following URI-encoded JSON
Pointers ({{!RFC6901}}, relative to the root schema) have the following
base URIs, and are identifiable by any listed URI in accordance with
{{fragments}} and
{{embedded}} above.


* `#` (document root)
    * canonical (and base) URI: `https://example.com/root.json`
    * canonical resource URI plus pointer fragment: `https://example.com/root.json#`
* `#/$defs/A`
    * base URI: `https://example.com/root.json`
    * canonical resource URI plus plain fragment: `https://example.com/root.json#foo`
    * canonical resource URI plus pointer fragment: `https://example.com/root.json#/$defs/A`
* `#/$defs/B`
    * canonical (and base) URI: `https://example.com/other.json`
    * canonical resource URI plus pointer fragment: `https://example.com/other.json#`
    * base URI of enclosing (root.json) resource plus fragment: `https://example.com/root.json#/$defs/B`
* `#/$defs/B/$defs/X`
    * base URI: `https://example.com/other.json`
    * canonical resource URI plus plain fragment: `https://example.com/other.json#bar`
    * canonical resource URI plus pointer fragment: `https://example.com/other.json#/$defs/X`
    * base URI of enclosing (root.json) resource plus fragment: `https://example.com/root.json#/$defs/B/$defs/X`
* `#/$defs/B/$defs/Y`
    * canonical (and base) URI: `https://example.com/t/inner.json`
    * canonical URI plus plain fragment: `https://example.com/t/inner.json#bar`
    * canonical URI plus pointer fragment: `https://example.com/t/inner.json#`
    * base URI of enclosing (other.json) resource plus fragment: `https://example.com/other.json#/$defs/Y`
    * base URI of enclosing (root.json) resource plus fragment: `https://example.com/root.json#/$defs/B/$defs/Y`
* `#/$defs/C`
    * canonical (and base) URI: `urn:uuid:ee564b8a-7a87-4125-8c96-e9f123d6766f`
    * canonical URI plus pointer fragment: `urn:uuid:ee564b8a-7a87-4125-8c96-e9f123d6766f#`
    * base URI of enclosing (root.json) resource plus fragment: `https://example.com/root.json#/$defs/C`

Note: The fragment part of the URI does not make it canonical or non-canonical,
rather, the base URI used (as part of the full URI with any fragment) is what
determines the canonical nature of the resulting full URI.

# Manipulating schema documents and references

Various tools have been created to rearrange schema documents
based on how and where references ("$ref") appear.  This appendix discusses
which use cases and actions are compliant with this specification.

## Bundling schema resources into a single document

A set of schema resources intended for use together can be organized
with each in its own schema document, all in the same schema document,
or any granularity of document grouping in between.

Numerous tools exist to perform various sorts of reference removal.
A common case of this is producing a single file where all references
can be resolved within that file.  This is typically done to simplify
distribution, or to simplify coding so that various invocations
of JSON Schema libraries do not have to keep track of and load
a large number of resources.

This transformation can be safely and reversibly done as long as
all static references (e.g. "$ref") use URI-references that resolve
to URIs using the canonical resource URI as the base, and all schema
resources have an absolute-URI as the "$id" in their root schema.

With these conditions met, each external resource can be copied
under "$defs", without breaking any references among the resources'
schema objects, and without changing any aspect of validation or
annotation results.  The names of the schemas under "$defs" do
not affect behavior, assuming they are each unique, as they
do not appear in the canonical URIs for the embedded resources.

## Reference removal is not always safe

Attempting to remove all references and produce a single schema document does not,
in all cases, produce a schema with identical behavior to the original form.

Since "$ref" is now treated like any other keyword, with other keywords allowed
in the same schema objects, fully supporting non-recursive "$ref" removal in
all cases can require relatively complex schema manipulations.  It is beyond
the scope of this specification to determine or provide a set of safe "$ref"
removal transformations, as they depend not only on the schema structure
but also on the intended usage.

# Example of recursive schema extension {#recursive-example}

Consider the following two schemas describing a simple
recursive tree structure, where each node in the tree
can have a "data" field of any type.  The first schema
allows and ignores other instance properties.  The second is
more strict and only allows the "data" and "children" properties.
An example input with "data" misspelled as "daat" is also shown.

tree schema, extensible:

~~~~~~~~~~
{::include ./examples/tree-schema.json}
~~~~~~~~~~

strict-tree schema, guards against misspelled properties:

~~~~~~~~~~
{::include ./examples/strict-tree-schema.json}
~~~~~~~~~~

input with misspelled field:

~~~ json
{
    "children": [ { "daat": 1 } ]
}
~~~

When we load these two schemas, we will notice the "$dynamicAnchor"
named "node" (note the lack of "#" as this is just the name)
present in each, resulting in the following full schema URIs:

* "https://example.com/tree#node"
* "https://example.com/strict-tree#node"

In addition, JSON Schema implementations keep track of the fact
that these fragments were created with "$dynamicAnchor".

If we apply the "strict-tree" schema to the input, we will follow
the "$ref" to the "tree" schema, examine its "children" subschema,
and find the "$dynamicRef": to "#node" (note the "#" for URI fragment syntax)
in its "items" subschema.  That reference resolves to
"https://example.com/tree#node", which is a URI with a fragment
created by "$dynamicAnchor".  Therefore we must examine the dynamic
scope before following the reference.

At this point, the dynamic path is
"#/$ref/properties/children/items/$dynamicRef", with a dynamic scope
containing (from the outermost scope to the innermost):

1. "https://example.com/strict-tree#"
2. "https://example.com/tree#"
3. "https://example.com/tree#/properties/children"
4. "https://example.com/tree#/properties/children/items"

Since we are looking for a plain name fragment, which can be
defined anywhere within a schema resource, the JSON Pointer fragments
are irrelevant to this check.  That means that we can remove those
fragments and eliminate consecutive duplicates, producing:

1. "https://example.com/strict-tree"
2. "https://example.com/tree"

In this case, the outermost resource also has a "node" fragment
defined by "$dynamicAnchor".  Therefore instead of resolving the
"$dynamicRef" to "https://example.com/tree#node", we resolve it to
"https://example.com/strict-tree#node".

This way, the recursion in the "tree" schema recurses to the root
of "strict-tree", instead of only applying "strict-tree" to the
input root, but applying "tree" to input children.

This example shows both "$dynamicAnchor"s in the same place
in each schema, specifically the resource root schema.
Since plain-name fragments are independent of the JSON structure,
this would work just as well if one or both of the node schema objects
were moved under "$defs".  It is the matching "$dynamicAnchor" values
which tell us how to resolve the dynamic reference, not any sort of
correlation in JSON structure.


# Implementing keyword dependencies {#impl-deps}

As noted in {{keyword-interactions}}, some keywords depend on the value
or successful evaluation outcome of other keywords within the same
schema evaluation or any of its successful sub-evaluations.  The
specifics of this mechanism are left up to each implementation.

As an example, the value of the `properties` keyword includes a set of
property names that is used by `additionalProperties`, and produces
information about which properties were successfully evaluated,
which is used in the implementation of `unevaluatedProperties`.

With this schema:

~~~~~~~~~~
{::include ./examples/point.json}
~~~~~~~~~~

The value of `properties` includes the property names
"X" and "Y", therefore regardless of the outcome of `properties`,
the `additionalProperties` schema is never applied to those
properties:

| Input | "additionalProperties" applied to | valid |
|---|---|---|
| `{"X": 1, "Y": 2}` | *(none)* | `true` |
| `{"X": 1, "Y": 2, "radius": 5}` | "radius" | `false` by `additionalProperties` |
| `{"X": "hello", "Y": "world"}` | *(none)* | `false` by `type` in `properties` |

Note that the `additionalProperties` subschema is never applied to
"X" or "Y" even when they are rejected by `properties`.

When using the point schema (without `additionalProperties`) via
a reference, `unevaluatedProperties` is required to get the same
validation outcomes, as shown in this schema:

~~~~~~~~~~
{::include ./examples/point-ref.json}
~~~~~~~~~~

Since `unevaluatedProperties` cannot "see" through the reference
(which could include a complex arrangement of references and conditionals
that would be non-trivial to analyze, unlike this example), it
depends on runtime evaluation results of `properties` rather than its
static value.

The following table shows the information produced by `properties` for
three different inputs, and how `unevaluatedProperties`
implementations could use that result.  Note that `unevaluatedProperties`
ends up applying to both properties in the third row, while
`additionalProperties` never applied to either of them.

| Input | successful "properties" evaluations | "unevaluatedProperties" applied to | valid |
|---|---|---|---|
| `{"X": 1, "Y": 2}` | "X", "Y" | *(none)* | `true` |
| `{"X": 1, "Y": 2, "radius": 5}` | "X", "Y" | "radius" | `false` by `unevaluatedProperties` |
| `{"X": "hello", "Y": "world"}` | *(none)* | "X", "Y" | `false` by both `unevaluatedProperties` and `type` in `properties` |

Similarly, the length of the `prefixItems` keyword's value is used
by `items`, and it produces information which is used by `unevaluatedItems`.

Consider
this schema for a structured log entry with a timestamp, action, and
username fields, and preventing additional fields:

~~~~~~~~~~
{::include ./examples/prefixItems.json}
~~~~~~~~~~

The length of the `prefixItems` keyword is 3, so `items` is applied
to items at index 3 or higher, as shown in table below:

| Input | "items" applied to | valid |
|---|---|---|
| `["2026-06-24T10:00:00Z", "created", "alice"]` | *(none)* | `true` (no elements beyond index 2) |
| `["2026-06-24T10:00:00Z", "created", "alice", "extra"]` | "extra" (at index 3) | `false` by `items` applied to index 3 |
| `["2026-06-24T10:00:00Z", "created"]` | *(none)* | `true` (not all `prefixItems` items need be applied) |
| `["2026-06-24T10:00:00Z", 42]` | *(none)* | `false` by `type` in `prefixItems` index 1 |
| `[]` | *(none)* | `true` (no subschemas from either keyword applied) |

As with our object properties example, using this schema (without `items`)
via a reference requires using `unevaluatedItems` to get the same
outcomes:

~~~~~~~~~~
{::include ./examples/prefixItems-ref.json}
~~~~~~~~~~

This schema, when applied to the inputs in the table below, produces
information from the `prefixItems` evaluation. Then,
`unevaluatedItems` uses the `prefixItems` information to start where `prefixItems`
left off, applying only to indices not covered by the `prefixItems` evaluation.

| Input | length of successful "prefixItems" evaluations | "unevaluatedItems" applied | valid |
|---|---|---|---|
| `["2026-06-24T10:00:00Z", "created", "alice"]` | 3 | *(none)* | `true` (no elements beyond index 2) |
| `["2026-06-24T10:00:00Z", "created", "alice", "extra"]` | 3 | "extra" (at index 3) | `false` by `unevaluatedItems` applied to index 3 |
| `["2026-06-24T10:00:00Z", "created"]` | 1 | *(none)* | `true` (no elements beyond index 1) |
| `["2026-06-24T10:00:00Z", 42]` | 1 | 42 (at index 1)| `false` by both `unevaluatedItems` and `type` in `prefixItems` at index 1 |
| `[]` | 0 | *(none)* | `true` (no subschemas from either keyword applied) |

Note that in the fourth row, `unevaluatedItems` ends up applied to index 1,
while `items` was not.

The following table summarizes which keywords have static values
on which adjacent keywords depend:

| Keyword | Value Information | Depended on by |
|---|---|---|
| `properties` | set of property names | `additionalProperties` |
| `patternProperties` | set of property regular expressions | `additionalProperties` |
| `prefixItems` | length of value | `items` |
| `minContains` | minimum number of successful `contains` validations | `contains` |
| `maxContains` | maximum number of successful `contains` validations | `contains` |

The following table summarizes which keywords, when successful, produce
information on which other keywords depend:

| Keyword | Information | Depended on by |
|---|---|---|
| `properties` | set of validated property names | `unevaluatedProperties` |
| `patternProperties` | set of validated property names | `unevaluatedProperties` |
| `additionalProperties` | all properties have been validated | `unevaluatedProperties` |
| `unevaluatedProperties` | all properties have been validated | `unevaluatedProperties` in parent schemas |
| `prefixItems` | validated prefix length | `unevaluatedItems` |
| `items` | all indices have been validated | `unevaluatedItems` |
| `contains` | validated indexes and/or index ranges | `unevaluatedItems` |
| `unevaluatedItems` | all indices have been validated | `unevaluatedItems` in parent schemas |
| `if` | subschema (not keyword) validation outcome | `then`, `else` |

Note that certain keywords always validate all remaining properties
or indices when successful, so there is no need for them to track
individual locations.

# Working with vocabularies {#vocabularies-appendix}

## Best practices for vocabulary and meta-schema authors

Vocabulary authors should
take care to avoid keyword name collisions if the vocabulary is intended
for broad use, and potentially combined with other vocabularies.  JSON
Schema does not provide any formal namespacing system, but also does
not constrain keyword names, allowing for any number of namespacing
approaches.

Vocabularies may build on each other, such as by defining the behavior
of their keywords with respect to the behavior of keywords from another
vocabulary, or by using a keyword from another vocabulary with
a restricted or expanded set of acceptable values.  Not all such
vocabulary re-use will result in a new vocabulary that is compatible
with the vocabulary on which it is built.  Vocabulary authors should
clearly document what level of compatibility, if any, is expected.

Meta-schema authors should not use "$vocabulary" to combine multiple
vocabularies that define conflicting syntax or semantics for the same
keyword.  As semantic conflicts are not generally detectable through
schema validation, implementations are not expected to detect such
conflicts.  If conflicting vocabularies are declared, the resulting
behavior is undefined.

Vocabulary authors SHOULD provide a meta-schema that validates the
expected usage of the vocabulary's keywords on their own.  Such meta-schemas
SHOULD not forbid additional keywords, and MUST not forbid any
keywords from the Core vocabulary.

It is recommended that meta-schema authors reference each vocabulary's
meta-schema using the ["allOf"](#allOf) keyword,
although other mechanisms for constructing the meta-schema may be
appropriate for certain use cases.

The recursive nature of meta-schemas makes the "$dynamicAnchor"
and "$dynamicRef" keywords particularly useful for extending
existing meta-schemas, as can be seen in the JSON Hyper-Schema
({{?I-D.handrews-json-schema-hyperschema}}) meta-schema
which extends the Validation meta-schema.

Meta-schemas may impose additional constraints, including describing
keywords not present in any vocabulary, beyond what the meta-schemas
associated with the declared vocabularies describe.  This allows for
restricting usage to a subset of a vocabulary, and for validating
locally defined keywords not intended for re-use.

However, meta-schemas should not contradict any vocabularies that
they declare, such as by requiring a different JSON type than
the vocabulary expects.  The resulting behavior is undefined.

Meta-schemas intended for local use, with no need to test for
vocabulary support in arbitrary implementations, can safely omit
"$vocabulary" entirely.

## Example meta-schema with vocabulary declarations {#example-meta-schema}

This meta-schema explicitly declares both the Core and Applicator vocabularies,
together with an extension vocabulary, and combines their meta-schemas with
an "allOf".  The extension vocabulary's meta-schema, which describes only the
keywords in that vocabulary, is shown after the main example meta-schema.

The main example meta-schema also restricts the usage of the Unevaluated
vocabulary by forbidding the keywords prefixed with "unevaluated", which
are particularly complex to implement.  This does not change the semantics
or set of keywords defined by the other vocabularies. It just ensures
that schemas using this meta-schema that attempt to use the keywords
prefixed with "unevaluated" will fail validation against this meta-schema.

Finally, this meta-schema describes the syntax of a keyword, "localKeyword",
that is not part of any vocabulary.  Presumably, the implementors and users
of this meta-schema will understand the semantics of "localKeyword".
JSON Schema does not define any mechanism for expressing keyword semantics
outside of vocabularies, making them unsuitable for use except in a
specific environment in which they are understood.

This meta-schema combines several vocabularies for general use.

~~~~~~~~~~
{::include ./examples/example-meta-schema.json}
~~~~~~~~~~

This meta-schema describes only a single extension vocabulary.

~~~~~~~~~~
{::include ./examples/example-vocab-meta-schema.json}
~~~~~~~~~~

As shown above, even though each of the single-vocabulary meta-schemas
referenced in the general-use meta-schema's "allOf" declares its
corresponding vocabulary, this new meta-schema must re-declare them.

The standard meta-schemas that combine all vocabularies defined by
the Core and Validation specification, and that combine all vocabularies
defined by those specifications as well as the Hyper-Schema specification
({{?I-D.handrews-json-schema-hyperschema}}),
demonstrate additional complex combinations.  These URIs for these
meta-schemas may be found in the Validation and Hyper-Schema specifications,
respectively.

While the general-use meta-schema can validate the syntax of "minDate",
it is the vocabulary that defines the logic behind the semantic meaning
of "minDate".  Without an understanding of the semantics (in this example,
that the input value must be a date equal to or after the date
provided as the keyword's value in the schema), an implementation can
only validate the syntactic usage.  In this case, that means validating
that it is a date-formatted string (using "pattern" to ensure that it is
validated even when "format" functions purely as an annotation, as explained
in {{format-vocab}}).


# References and generative use cases

While the presence of references is expected to be transparent
to validation results, generative use cases such as code generators
and UI renderers often consider references to be semantically significant.

To make such use case-specific semantics explicit, the best practice
is to create an annotation keyword for use in the same
schema object alongside of a reference keyword such as "$ref".

For example, here is a hypothetical keyword for determining
whether a code generator should consider the reference
target to be a distinct class, and how those classes are related.
Note that this example is solely for illustrative purposes, and is
not intended to propose a functional code generation keyword.

~~~ json
{
  "allOf": [
    {
      "classRelation": "is-a",
      "$ref": "classes/base.json"
    },
    {
      "$ref": "fields/common.json"
    }
  ],
  "properties": {
    "foo": {
      "classRelation": "has-a",
      "$ref": "classes/foo.json"
    },
    "date": {
      "$ref": "types/dateStruct.json"
    }
  }
}
~~~

Here, this schema represents some sort of object-oriented class.
The first reference in the "allOf" is noted as the base class.
The second is not assigned a class relationship, meaning that the
code generator should combine the target's definition with this
one as if no reference were involved.

Looking at the properties, "foo" is flagged as object composition,
while the "date" property is not.  It is simply a field with
sub-fields, rather than an instance of a distinct class.

This style of usage requires the annotation to be in the same object
as the reference, which must be recognizable as a reference.

# Important changes from JSON Schema 2020-12 {#changes-from-2020-12}

This appendix is non-normative.  It summarizes changes from "2020-12"
that can affect implementations.

* Applicators are no longer required to produce annotations.
* Keywords with behavior defined in terms of annotations are
  now defined in terms of behavior, allowing choice of implementation
  mechanism.
* An annotation's value is always the keyword's value ({{annotations}}).
  Computed annotation values are no longer permitted.
* Relevance ({{relevance}}) governs both output and dependency
  information, replacing the 2020-12 rules for discarding annotations
  from failed subschemas.
* Keywords are not permitted to modify the input during evaluation
  ({{val-ann}}).  Modifications need to be in a separate step.
* "application/json-schema+json" is the media type for JSON Schema.
  "application/schema+json" is registered as an obsolete alias
  ({{iana-considerations}}).
* Format checking is more clearly a requirement, meeting schema authors'
  expectations.  Several format attributes are much more narrowly defined
  so that implementations validate more consistently with each other.

# Acknowledgments

This draft is based on great amounts of superb work by creators
and contributors to JSON Schema.  The authors of the 2020-12 spec
include Ben Hutton and Greg Dennis.  Thanks also to Jason Desrosiers.

Past contributors include, with thanks:
Gary Court,
Francis Galiegue,
Kris Zyp,
Geraint Luff
Daniel Perrett,
Erik Wilde,
Evgeny Poberezkin,
Brad Bowman,
Gowry Sankar,
Donald Pipowitch,
Dave Finlay,
Denis Laxalde,
Phil Sturgeon,
Shawn Silverman,
and Karen Etheridge.

# Change Log

This section to be removed before leaving Internet-Draft status.

## draft-ietf-jsonschema-json-schema-04

* Remove footnotes, folding into text or resolving issue or deleting.
* Strengthen requirements for 'format' in several ways, both overall
and for individual format attributes.
* Request an IANA registry for format attributes.
* Updates the IANA registry request for "application/json-schema+json".
* Move some more details on vocabularies to the meta-schema section.

## draft-ietf-jsonschema-json-schema-03

* Define and use "JSON text" and "JSON value" better.
* Add examples for the rest of keywords unless they're very similar to an
  existing example.
* Simplify the annotation model while keeping it functionally the same.  Moved
  implementation advice regarding annotations to a more clearly optional appendix.
* Make vocabulary sections more obvious & consistently named.
* Simplify language around how a keyword should "validate" or "accept" input.

## draft-ietf-jsonschema-json-schema-02

* Add a section near the front of the document explaining what sections
  are written for distinct readers
* Add examples for keywords up to the end of section 6 (up to "unevaluatedProperties")
* Move annotation implementation suggestions out of the normative core
  text and into an informative appendix, simplifying the main text for
  readers who are not implementing

## draft-ietf-jsonschema-json-schema-01

* Clarify terminology by using JSON Text when talking about serialized JSON, and
structured document when talking about what a schema operates on.
* Add examples for $anchor, $ref, $defs, $comment, allOf, if and then

## draft-ietf-jsonschema-json-schema-00

Compared to the "2020-12" version of JSON Schema, this draft makes the following changes.

* Consolidate the 2020-12 core and validation documents
* Delevel headers for a more readable Table of Contents
* Shift terminology to a terminology section
* Reorder conceptually: intro, keywords, processing and output, extensibility.
* Define input and instance as different things.



