#!/usr/bin/env python3
"""
Script test API endpoints
Dùng khi curl gặp vấn đề với JSON trên Windows Git Bash
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_crop_info():
    print("\n" + "="*60)
    print("Test 1: /crop-info")
    print("="*60)
    response = requests.get(f"{BASE_URL}/crop-info")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))

def test_shi_index():
    print("\n" + "="*60)
    print("Test 2: /shi-index")
    print("="*60)
    response = requests.get(f"{BASE_URL}/shi-index")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))

def test_conversational_bi_get():
    print("\n" + "="*60)
    print("Test 3: /conversational-bi (GET)")
    print("="*60)
    response = requests.get(f"{BASE_URL}/conversational-bi?question=Mùa vụ lúa có ổn không?")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))

def test_conversational_bi_post():
    print("\n" + "="*60)
    print("Test 4: /conversational-bi (POST)")
    print("="*60)
    payload = {"question": "Mùa vụ lúa có ổn không?"}
    response = requests.post(
        f"{BASE_URL}/conversational-bi",
        json=payload
    )
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    print("🧪 Testing AgroBI API Endpoints...")
    
    try:
        test_crop_info()
        test_shi_index()
        test_conversational_bi_get()
        test_conversational_bi_post()
        print("\n✅ All tests completed!")
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Cannot connect to server at http://localhost:8000")
        print("   Make sure the server is running: uvicorn main:app --reload")
    except Exception as e:
        print(f"\n❌ Error: {e}")
