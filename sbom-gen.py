#!/usr/bin/env python3
"""
Simple Snyk SBOM Generator
Gets SBOMs for all projects in an organization
"""

import requests
import json
import os
from datetime import datetime

def get_user_inputs():
    """Get required inputs from user"""
    print("Snyk SBOM Generator")
    print("=" * 30)
    
    # Get Snyk tenant
    print("\n1. Select Snyk Tenant:")
    print("   1. US")
    print("   2. EU")
    
    tenant_choice = input("Choose tenant (1 or 2): ").strip()
    if tenant_choice == "2":
        base_url = "https://api.eu.snyk.io"
        tenant = "EU"
    else:
        base_url = "https://api.snyk.io"
        tenant = "US"
    
    # Get API token
    api_token = input("\n2. Enter your Snyk API token: ").strip()
    if not api_token:
        raise ValueError("API token is required")
    
    # Get Org ID
    org_id = input("\n3. Enter your Organization ID: ").strip()
    if not org_id:
        raise ValueError("Organization ID is required")
    
    print(f"\nConfiguration:")
    print(f"Tenant: {tenant}")
    print(f"Base URL: {base_url}")
    print(f"Org ID: {org_id}")
    print(f"Token: {api_token[:10]}...")
    
    return base_url, api_token, org_id

def get_projects(base_url, api_token, org_id):
    """Get all projects for the organization"""
    print(f"\nFetching projects for org: {org_id}")
    
    headers = {
        'Authorization': f'token {api_token}',
        'Content-Type': 'application/json'
    }
    
    url = f"{base_url}/rest/orgs/{org_id}/projects"
    params = {'version': '2024-10-15'}
    
    projects = []
    
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        
        data = response.json()
        projects = data.get('data', [])
        
        print(f"Found {len(projects)} projects")
        return projects
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching projects: {e}")
        if hasattr(e, 'response') and e.response:
            print(f"Response: {e.response.text}")
        return []

def generate_sbom(base_url, api_token, org_id, project_id, project_name):
    """Generate SBOM for a specific project"""
    print(f"Generating SBOM for: {project_name}")
    
    headers = {
        'Authorization': f'token {api_token}',
        'Content-Type': 'application/json'
    }
    
    url = f"{base_url}/rest/orgs/{org_id}/projects/{project_id}/sbom"
    params = {
        'version': '2024-10-15',
        'format': 'spdx2.3+json'
    }
    
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        
        sbom_data = response.json()
        
        # Create filename
        safe_name = "".join(c for c in project_name if c.isalnum() or c in (' ', '-', '_')).rstrip()
        filename = f"sbom_{safe_name}_{project_id}.json"
        
        # Save SBOM
        with open(filename, 'w') as f:
            json.dump(sbom_data, f, indent=2)
        
        print(f"✓ Saved: {filename}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Failed to generate SBOM for {project_name}: {e}")
        return False

def main():
    try:
        # Get user inputs
        base_url, api_token, org_id = get_user_inputs()
        
        # Get all projects
        projects = get_projects(base_url, api_token, org_id)
        
        if not projects:
            print("No projects found or error occurred")
            return
        
        # Generate SBOMs
        print(f"\nGenerating SBOMs for {len(projects)} projects...")
        print("-" * 50)
        
        successful = 0
        failed = 0
        
        for project in projects:
            project_id = project.get('id')
            project_name = project.get('attributes', {}).get('name', 'Unknown')
            
            if generate_sbom(base_url, api_token, org_id, project_id, project_name):
                successful += 1
            else:
                failed += 1
        
        print("-" * 50)
        print(f"Summary:")
        print(f"✓ Successful: {successful}")
        print(f"✗ Failed: {failed}")
        print(f"📁 Files saved in current directory")
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
