# ⚡ Quick Reference - Code Inspector

## 🚀 1. Test DSA Sample Project

### Via Script (Easiest!)
```bash
./test_dsa_project.sh
```

### Via Command Line
```bash
# Test Student 1
python main.py --student-code student/student1_excellent.py --reference-code reference/dsa_sorting_comparison.py

# Test Student 2
python main.py --student-code student/student2_good.py --reference-code reference/dsa_sorting_comparison.py

# Test Student 3
python main.py --student-code student/student3_needs_improvement.py --reference-code reference/dsa_sorting_comparison.py
```

### Via Web Interface
```bash
# 1. Start server (if not running)
python app.py

# 2. Open browser
http://localhost:5000

# 3. Upload files:
#    - Reference: reference/dsa_sorting_comparison.py
#    - Student: student/student1_excellent.py
#
# 4. Click "Evaluate Code"
```

---

## 🔗 2. Test GitHub Project

### Web Interface
1. Go to http://localhost:5000
2. Select tab "**GitHub Repository**"
3. **Student GitHub URL**: `https://github.com/username/student-repo`
4. **Reference Code Source**: Choose "GitHub URL"
5. **Reference GitHub URL**: `https://github.com/username/reference-repo`
6. Click "**Evaluate Repository**"

### Command Line
```bash
python main.py \
  --github-url https://github.com/username/student-repo \
  --reference-code reference/dsa_sorting_comparison.py
```

---

## 📋 3. Common Commands

### Start Web Server
```bash
python app.py
# Opens at http://localhost:5000
```

### Run Sample Test
```bash
python main.py \
  --student-code samples/student_code_high_similarity.py \
  --reference-code samples/reference_code.py
```

### Generate All Report Formats
```bash
python main.py \
  --student-code student/student1_excellent.py \
  --reference-code reference/dsa_sorting_comparison.py \
  --format all \
  --output-dir reports
```

### Test GitHub Project
```bash
python main.py \
  --github-url https://github.com/username/repo \
  --reference-code reference/dsa_sorting_comparison.py
```

---

## 🎯 4. Project Files

### Sample Project Structure
```
CodeInspector/
├── reference/
│   └── dsa_sorting_comparison.py    # Reference (ideal code)
│
├── student/
│   ├── student1_excellent.py         # Score: 78.48% ✅
│   ├── student2_good.py              # Score: 71.70% ✅
│   └── student3_needs_improvement.py # Score: 66.09% ❌
│
├── samples/                          # Original sample files
│   ├── reference_code.py
│   ├── student_code_high_similarity.py
│   ├── student_code_medium_similarity.py
│   └── student_code_low_similarity.py
│
├── reports/                          # Generated reports
├── uploads/                          # Uploaded files
└── templates/                        # Web UI templates
```

---

## ⚙️ 5. Features

### ✅ Auto-Detect Language
- Bahasa terdeteksi otomatis dari:
  - File extension (`.py`, `.java`, `.js`)
  - Code content (syntax patterns)
  - GitHub repo analysis

### ✅ GitHub URL Support
- Student code: ✅ GitHub URL
- Reference code: ✅ GitHub URL
- Compare 2 repos langsung!

### ✅ Multiple Input Methods
- Upload file
- Paste code
- GitHub URL

---

## 📊 6. Understanding Results

### Score Breakdown
```
Final Score = (CodeBERT × 60%) + (Token × 40%)
```

### Grade Scale
- **A**: 90-100% (Excellent)
- **B**: 80-89% (Good)
- **C**: 70-79% (Satisfactory)
- **D**: 60-69% (Needs Improvement)
- **F**: <60% (Fail)

### Pass Threshold
- Default: **70%**
- Status: PASSED if ≥ 70%

---

## 🎓 7. DSA Project Info

### Requirements
- [x] 3 Sorting algorithms (Bubble, Quick, Merge)
- [x] OOP structure
- [x] Performance measurement
- [x] Comparison visualization
- [x] Multiple test sizes

### Expected Scores
| Student | Score | Grade | Status |
|---------|-------|-------|--------|
| Student 1 | 78.48% | C | ✅ PASSED |
| Student 2 | 71.70% | C | ✅ PASSED |
| Student 3 | 66.09% | D | ❌ FAILED |

---

## 🔧 8. Troubleshooting

### Server Not Starting?
```bash
# Check if port 5000 is in use
lsof -i :5000

# Kill process if needed
kill -9 <PID>

# Restart
python app.py
```

### Import Error?
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### Disk Space Full?
```bash
# Clean up
rm -rf .venv
rm -rf reports/*
rm -rf uploads/*

# Reinstall
pip install -r requirements.txt
```

---

## 📚 9. Documentation

- **PROJECT_DSA_SORTING.md** - DSA project complete guide
- **TESTING_RESULTS.md** - Detailed test analysis
- **README.md** - Code Inspector main documentation
- **QUICKSTART.md** - Quick start guide

---

## 💡 10. Tips

### For Best Results
1. ✅ Use meaningful variable names
2. ✅ Follow reference structure
3. ✅ Add proper documentation
4. ✅ Implement all requirements
5. ✅ Test with multiple datasets

### For Testing
1. 🔍 Use "Auto-Detect" for language
2. 🔗 Use GitHub URL for convenience
3. 📊 Check both CodeBERT and Token scores
4. 📝 Read recommendations in report

---

## 🚀 Ready to Test?

### Quick Start
```bash
# 1. Start server
python app.py

# 2. Open browser
# http://localhost:5000

# 3. Test sample project
./test_dsa_project.sh

# 4. Or provide your GitHub URL!
```

---

**Need Help?** Check README.md or open an issue on GitHub! 🎯
