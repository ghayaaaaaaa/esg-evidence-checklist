# ESG Evidence Checklist

A local Python CLI that turns a small synthetic indicator table into an evidence-coverage summary by environmental, social, and governance topic. It reports counts only and never prints source notes or evidence references.

## Run

Use Python 3.11 or newer from this directory:

```bash
python -m esg_checklist --demo
python -m esg_checklist --input path/to/indicators.csv
```

The CSV requires `indicator` and `status` columns. Accepted statuses are `available`, `planned`, and `missing`.

## Method and limitations

Indicator names are mapped through a short, explicit local dictionary. Unknown indicators are reported as unmapped counts. This tool does not parse documents, score compliance, verify claims, or determine regulatory alignment. Its output is an organizational checklist only.

## Data and provenance

The demonstration indicators are synthetic constants in source and contain no company, client, or participant documents. This AI-assisted portfolio demo is inspired by an ESG document-analysis theme in a folder supplied by Ghaya. The original files, notebook outputs, model assets, and company data are excluded. No model was trained and no accuracy or compliance claim is made. No open-source license is included.
