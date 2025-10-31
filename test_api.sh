#!/bin/bash

# AIDAR API Test Script
# Tests all API endpoints to verify functionality

API_URL="${1:-http://localhost:5000/api}"

echo "========================================"
echo "AIDAR API Test Suite"
echo "Testing: $API_URL"
echo "========================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Test counter
PASSED=0
FAILED=0

test_endpoint() {
    local name=$1
    local url=$2
    local method=${3:-GET}
    local data=$4
    
    echo -n "Testing $name... "
    
    if [ -z "$data" ]; then
        response=$(curl -s -w "\n%{http_code}" -X $method "$url")
    else
        response=$(curl -s -w "\n%{http_code}" -X $method "$url" \
            -H "Content-Type: application/json" \
            -d "$data")
    fi
    
    http_code=$(echo "$response" | tail -n1)
    body=$(echo "$response" | head -n-1)
    
    if [ "$http_code" -ge 200 ] && [ "$http_code" -lt 300 ]; then
        echo -e "${GREEN}✓ PASSED${NC} (HTTP $http_code)"
        PASSED=$((PASSED + 1))
        return 0
    else
        echo -e "${RED}✗ FAILED${NC} (HTTP $http_code)"
        echo "Response: $body"
        FAILED=$((FAILED + 1))
        return 1
    fi
}

# Test 1: Health Check
test_endpoint "Health Check" "${API_URL%/api}/health"

# Test 2: Root Endpoint
test_endpoint "Root Endpoint" "${API_URL%/api}/"

# Test 3: Report Test Endpoint
test_endpoint "Report Test" "$API_URL/report/test"

# Test 4: Dashboard Test Endpoint
test_endpoint "Dashboard Test" "$API_URL/dashboard/test"

# Test 5: Submit Report
echo ""
echo "Testing Report Submission..."
REPORT_DATA='{
  "description": "Test incident: Building fire at Main Street. Multiple floors affected!",
  "latitude": 40.7580,
  "longitude": -73.9855,
  "phone": "+1234567890"
}'

response=$(curl -s -w "\n%{http_code}" -X POST "$API_URL/report" \
    -H "Content-Type: application/json" \
    -d "$REPORT_DATA")

http_code=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)

if [ "$http_code" -eq 201 ]; then
    echo -e "${GREEN}✓ Report Submission PASSED${NC} (HTTP $http_code)"
    PASSED=$((PASSED + 1))
    
    # Extract incident ID
    INCIDENT_ID=$(echo "$body" | grep -o '"id":[0-9]*' | grep -o '[0-9]*' | head -1)
    echo "  Created incident ID: $INCIDENT_ID"
else
    echo -e "${RED}✗ Report Submission FAILED${NC} (HTTP $http_code)"
    echo "Response: $body"
    FAILED=$((FAILED + 1))
    INCIDENT_ID=""
fi

# Test 6: Get All Incidents
test_endpoint "Get All Incidents" "$API_URL/incidents"

# Test 7: Get Incidents with Filter
test_endpoint "Filter by Status" "$API_URL/incidents?status=Pending"

# Test 8: Get Statistics
test_endpoint "Get Statistics" "$API_URL/incidents/stats"

# Test 9: Get Hotspots
test_endpoint "Get Hotspots" "$API_URL/hotspots"

# Test 10: Get Specific Report (if we created one)
if [ ! -z "$INCIDENT_ID" ]; then
    test_endpoint "Get Specific Report" "$API_URL/report/$INCIDENT_ID"
    
    # Test 11: Update Incident Status
    UPDATE_DATA='{"status": "In Progress"}'
    test_endpoint "Update Status" "$API_URL/incidents/$INCIDENT_ID" "PATCH" "$UPDATE_DATA"
fi

# Summary
echo ""
echo "========================================"
echo "Test Results"
echo "========================================"
echo -e "Total Tests: $((PASSED + FAILED))"
echo -e "${GREEN}Passed: $PASSED${NC}"
echo -e "${RED}Failed: $FAILED${NC}"
echo ""

if [ $FAILED -eq 0 ]; then
    echo -e "${GREEN}All tests passed! ✓${NC}"
    exit 0
else
    echo -e "${RED}Some tests failed. Check the output above.${NC}"
    exit 1
fi
