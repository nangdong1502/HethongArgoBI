"""Direct test of the get_seasons function"""
import sys
import os

# Make sure we can import from current directory
sys.path.insert(0, os.path.dirname(__file__))

from main import get_seasons

try:
    print("Testing get_seasons endpoint...")
    result = get_seasons()
    print(f"\n✅ Success! Retrieved {len(result)} seasons:")
    for season in result:
        print(f"  Season {season['season_id']}: {season['start_date']} to {season['end_date']}")
    
    print("\n📋 Full response:")
    import json
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
