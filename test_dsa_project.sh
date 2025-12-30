#!/bin/bash

# Quick Test Script for DSA Project
# Tests all student submissions against reference code

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║        Code Inspector - DSA Project Testing                 ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

REFERENCE="reference/dsa_sorting_comparison.py"

# Check if reference exists
if [ ! -f "$REFERENCE" ]; then
    echo "❌ Error: Reference file not found!"
    echo "   Expected: $REFERENCE"
    exit 1
fi

echo "📋 Reference Code: $REFERENCE"
echo ""

# Test Student 1
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎓 Testing Student 1: Ahmad Rizki (Excellent)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
python main.py \
  --student-code student/student1_excellent.py \
  --reference-code "$REFERENCE" \
  --format text \
  --output-dir reports/student1 2>&1 | grep -A 6 "Final Score" || echo "Test completed"
echo ""

# Test Student 2
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎓 Testing Student 2: Siti Nurhaliza (Good)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
python main.py \
  --student-code student/student2_good.py \
  --reference-code "$REFERENCE" \
  --format text \
  --output-dir reports/student2 2>&1 | grep -A 6 "Final Score" || echo "Test completed"
echo ""

# Test Student 3
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎓 Testing Student 3: Budi Santoso (Needs Improvement)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
python main.py \
  --student-code student/student3_needs_improvement.py \
  --reference-code "$REFERENCE" \
  --format text \
  --output-dir reports/student3 2>&1 | grep -A 6 "Final Score" || echo "Test completed"
echo ""

echo "════════════════════════════════════════════════════════════════"
echo "✅ All tests completed!"
echo ""
echo "📊 Reports saved in:"
echo "   • reports/student1/"
echo "   • reports/student2/"
echo "   • reports/student3/"
echo ""
echo "📖 See TESTING_RESULTS.md for detailed analysis"
echo "════════════════════════════════════════════════════════════════"
echo ""
