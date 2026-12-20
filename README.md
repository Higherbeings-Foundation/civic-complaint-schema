# civic-complaint-schema

A shared JSON Schema for civic complaints in India: what the problem is, where it is, which office it was routed to, and its status.

It comes from [Higherbeings](https://higherbeings.in)' free complaint tool at [higherbeings.in/smart-governance](https://higherbeings.in/smart-governance). Publishing it lets grievance portals, civic apps and researchers describe complaints the same way, so they can be compared, de-duplicated and tracked across systems.

## What's here

- `schema/complaint.schema.json`: the complaint record (JSON Schema 2020-12)
- `schema/categories.json`: each category and the department that usually handles it
- `examples/`: valid records

The schema holds **no personal data** about the person who filed the complaint, by design. Keep names, phone numbers and addresses of complainants in a separate, access-controlled store.

Pincodes must be 6 digits and not start with 0. Coordinates are bounded to India's extent.

## Test

```bash
pip install "jsonschema>=4.18"
python -m unittest discover -s tests -t .
```

## Contributing

Category lists and department names differ between states and cities. Pull requests that add or correct them are welcome.

## Licence

MIT, © Higherbeings Foundation.
