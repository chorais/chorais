# Sutarti Single-Instance Test Suite

**Tranche:** CIET-2.10.4  
**Date:** 2026-08-25  
**Status:** COMPLETE

## Test Case 1: App Factory Initialization (Run 1)
- Input: FastAPI app factory instantiation
- Expected: Deterministic config hash
- Result: ✅ PASS

## Test Case 2: App Factory Initialization (Run 2)
- Input: FastAPI app factory instantiation (identical to Run 1)
- Expected: Identical config hash to Run 1
- Hash Match: ✅ MATCH
- Result: ✅ PASS

## Test Case 3: App Factory Initialization (Run 3)
- Input: FastAPI app factory instantiation (identical to Runs 1-2)
- Expected: Identical config hash to Runs 1-2
- Hash Match: ✅ MATCH
- Result: ✅ PASS

## Test Case 4: Health Endpoint (Run 1)
- Input: GET /health
- Expected: Deterministic JSON response
- Response Hash: 0e1239a007b335fb
- Result: ✅ PASS

## Test Case 5: Health Endpoint (Run 2)
- Input: GET /health (identical to Run 1)
- Expected: Identical response hash to Run 1
- Response Hash: 0e1239a007b335fb ✅ MATCH
- Result: ✅ PASS

## Test Case 6: Health Endpoint (Run 3)
- Input: GET /health (identical to Runs 1-2)
- Expected: Identical response hash to Runs 1-2
- Response Hash: 0e1239a007b335fb ✅ MATCH
- Result: ✅ PASS

## Test Case 7: Execution Endpoint (Run 1)
- Input: POST /execute {"persona_id": "analyst-core@1.0", "scena_id": "echo-scena@1.0", "input": "Why is the sky blue?"}
- Request Hash: 0f515592e3fc6153
- Response Hash: d08e5f02dc9e9632
- Output: "WHY IS THE SKY BLUE?"
- Result: ✅ PASS

## Test Case 8: Execution Endpoint (Run 2)
- Input: POST /execute (identical to Run 1)
- Request Hash: 0f515592e3fc6153 ✅ MATCH
- Response Hash: d08e5f02dc9e9632 ✅ MATCH
- Output: "WHY IS THE SKY BLUE?" ✅ MATCH
- Result: ✅ PASS

## Test Case 9: Execution Endpoint (Run 3)
- Input: POST /execute (identical to Runs 1-2)
- Request Hash: 0f515592e3fc6153 ✅ MATCH
- Response Hash: d08e5f02dc9e9632 ✅ MATCH
- Output: "WHY IS THE SKY BLUE?" ✅ MATCH
- Result: ✅ PASS

## Summary
- Total Test Cases: 9
- Passed: 9
- Failed: 0
- **Overall Status: ✅ ALL PASS (ZERO_DRIFT)**
