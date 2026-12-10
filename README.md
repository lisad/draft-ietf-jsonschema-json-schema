<!-- regenerate: off (set to off if you edit this file) -->

# JSON Schema

This is the working area for the JSONSchema working group's Internet-Draft, "JSON Schema".

* [Editor's Copy](https://lisad.github.io/draft-ietf-jsonschema-json-schema/#go.draft-ietf-jsonschema-json-schema.html)
* [Datatracker Page](https://datatracker.ietf.org/doc/draft-ietf-jsonschema-json-schema)
* [Individual Draft](https://datatracker.ietf.org/doc/html/draft-ietf-jsonschema-json-schema)
* [Compare Editor's Copy to Individual Draft](https://lisad.github.io/draft-ietf-jsonschema-json-schema/#go.draft-ietf-jsonschema-json-schema.diff)


## Contributing

As a WG document, contributions to the draft need to be made to the WG mailing list.  See the
[guidelines for contributions](https://github.com/lisad/draft-ietf-jsonschema-json-schema/blob/main/CONTRIBUTING.md).

Please note that issues are used in this repository as a way of managing tasks and issues for the authors, and should
not be used to replace mailing list discussion, lest it fragment participation.  

## Building, making

Check all the included examples as valid JSON and against the 2020-12 meta schema:

% python3.11 validate-examples.py

build HTML output:

% make

## For implementors

The examples in this specification's tests may be useful for implementors, especially the lists
of valid and invalid URIs, email addresses, and dates, times and durations and IDN hostnames.

E.g. To test the date, time and duration cases against the jsonschema library:

% python3.11 format-checks/validate-date-time-formats.py

To run the date-time, IDN hostname and URI cases through a real 2020-12 schema
validation (the jsonschema library with format assertion on), and see where the
library disagrees with the spec:

% python3.11 format-checks/validate-formats-jsonschema.py
