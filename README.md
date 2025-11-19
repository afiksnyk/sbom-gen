# Snyk SBOM Generator

A simple Python script to generate Software Bill of Materials (SBOM) for all projects in a Snyk organization.

## Overview

This tool connects to the Snyk API (US or EU tenant) and generates SPDX 2.3 format SBOMs for all projects within a specified organization. Each SBOM is saved as a JSON file in the current directory.

## Features

- ✅ Supports both Snyk US and EU tenants
- ✅ Fetches all projects from an organization
- ✅ Generates SPDX 2.3 format SBOMs
- ✅ Saves individual SBOM files for each project
- ✅ Provides progress feedback and summary statistics

## Prerequisites

- Python 3.6 or higher
- Snyk API token with appropriate permissions
- Snyk Organization ID

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd sbom-gen
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the script:
```bash
python3 sbom-gen.py
```

2. Follow the interactive prompts:
   - Select Snyk tenant (US or EU)
   - Enter your Snyk API token
   - Enter your Organization ID

3. The script will:
   - Fetch all projects in the organization
   - Generate SBOMs for each project
   - Save them as JSON files in the current directory

## Output

SBOM files are saved with the naming pattern:
```
sbom_{project_name}_{project_id}.json
```

For example:
- `sbom_my-app_abc123def456.json`
- `sbom_backend-service_xyz789ghi012.json`

## Configuration

### Getting Your Snyk API Token

1. Log in to [Snyk](https://app.snyk.io) (or [Snyk EU](https://app.eu.snyk.io))
2. Navigate to Settings → General → Account
3. Copy your API token from the "Auth Token" section

### Finding Your Organization ID

1. Log in to Snyk
2. Select your organization
3. The Organization ID is visible in the URL: `https://app.snyk.io/org/{org-id}/...`
   - Or go to Settings → General → Organization ID

## Requirements

- `requests` - For making HTTP requests to the Snyk API

## Error Handling

The script includes error handling for:
- Missing API token or Organization ID
- Network connection issues
- API authentication failures
- Individual project SBOM generation failures

A summary is displayed at the end showing successful and failed operations.

## Example Output

```
Snyk SBOM Generator
==============================

1. Select Snyk Tenant:
   1. US
   2. EU
Choose tenant (1 or 2): 1

2. Enter your Snyk API token: your-token-here

3. Enter your Organization ID: your-org-id-here

Fetching projects for org: your-org-id-here
Found 5 projects

Generating SBOMs for 5 projects...
--------------------------------------------------
Generating SBOM for: my-app
✓ Saved: sbom_my-app_abc123def456.json
Generating SBOM for: backend-service
✓ Saved: sbom_backend-service_xyz789ghi012.json
...
--------------------------------------------------
Summary:
✓ Successful: 5
✗ Failed: 0
📁 Files saved in current directory
```

## API Version

This script uses Snyk API version `2024-10-15` and outputs SBOMs in SPDX 2.3 JSON format.

## License

[Add your license here]

## Contributing

[Add contributing guidelines here]

## Support

For issues related to:
- **This script**: Open an issue in this repository
- **Snyk API**: Consult [Snyk API documentation](https://docs.snyk.io/snyk-api)

