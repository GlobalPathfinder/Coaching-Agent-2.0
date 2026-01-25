#!/usr/bin/env python3
"""
Simple test script to verify the Flask app works
"""

import sys
import os

# Suppress Flask startup messages for cleaner output
os.environ['WERKZEUG_RUN_MAIN'] = 'true'

try:
    # Import the Flask app
    from app import app, get_agent

    print("✓ Flask app imported successfully")

    # Test agent initialization
    agent = get_agent()
    print(f"✓ Agent initialized (demo_mode: {agent.demo_mode})")

    # Test Flask routes are registered
    routes = [str(rule) for rule in app.url_map.iter_rules()]
    expected_routes = ['/', '/api/health', '/api/generate-roadmap']

    for route in expected_routes:
        if route in routes:
            print(f"✓ Route registered: {route}")
        else:
            print(f"✗ Route missing: {route}")
            sys.exit(1)

    # Test with Flask test client
    with app.test_client() as client:
        # Test index page
        response = client.get('/')
        if response.status_code == 200:
            print("✓ Index page loads successfully")
        else:
            print(f"✗ Index page failed: {response.status_code}")
            sys.exit(1)

        # Test health endpoint
        response = client.get('/api/health')
        if response.status_code == 200:
            data = response.get_json()
            print(f"✓ Health endpoint works: {data['status']}")
        else:
            print(f"✗ Health endpoint failed: {response.status_code}")
            sys.exit(1)

        # Test roadmap generation (demo mode)
        test_profile = {
            "job_title": "Test Engineer",
            "company": "Test Corp",
            "experience": "5",
            "values": "growth, impact",
            "interests": "technology",
            "goals": "advance career",
            "scenario_1": "Senior Engineer",
            "scenario_2": "Lead Engineer",
            "scenario_3": "Engineering Manager"
        }

        response = client.post('/api/generate-roadmap',
                               json=test_profile,
                               content_type='application/json')

        if response.status_code == 200:
            data = response.get_json()
            if data.get('success'):
                print("✓ Roadmap generation works")
                print(f"  - Scenarios analyzed: {data.get('scenarios_analyzed')}")
                print(f"  - Roadmap length: {len(data.get('roadmap', ''))} chars")
            else:
                print(f"✗ Roadmap generation failed: {data.get('error')}")
                sys.exit(1)
        else:
            print(f"✗ Roadmap API failed: {response.status_code}")
            sys.exit(1)

    print("\n" + "="*60)
    print("🎉 ALL TESTS PASSED!")
    print("="*60)
    print("\nThe web application is ready to use!")
    print("\nTo start the server, run:")
    print("  python app.py")
    print("\nThen open your browser to:")
    print("  http://localhost:5000")
    print("="*60)

except Exception as e:
    print(f"\n✗ Error during testing: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
