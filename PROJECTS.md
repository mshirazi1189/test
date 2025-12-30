# Projects in This Repository

This repository contains two distinct projects:

## 1. C++17 Multi-threaded Item Manager (Root Directory)

A console application demonstrating concurrent file operations with JSON serialization.

**Location**: Root directory (`/`)

**Files**:
- `include/` - Header files (Config, Item, ThreadManagement)
- `src/` - Source files (main.cpp)
- `Makefile` - Build configuration
- `items.json` - Sample data file

**Build & Run**:
```bash
make
./main 5  # Writer mode: spawn 5 threads
./main items.json  # Reader mode: read from file
```

**Language**: C++17  
**Dependencies**: nlohmann/json, C++ standard library (threading)

---

## 2. Avatar Lip-Sync Animation Service (avatar-service/)

A complete Python FastAPI service with web frontend for 3D avatar lip-sync animations.

**Location**: `avatar-service/` directory

**Structure**:
```
avatar-service/
├── backend/          Python FastAPI server
├── frontend/         HTML/CSS/JS with Three.js
├── *.md             Comprehensive documentation
└── test_api.py      API testing script
```

**Quick Start**:
```bash
# Backend
cd avatar-service/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python setup_nltk.py
python -m uvicorn main:app --reload

# Frontend (new terminal)
cd avatar-service/frontend
open index.html  # Or python3 serve.py
```

**Language**: Python, JavaScript  
**Frameworks**: FastAPI, Three.js  
**Features**: Text-to-phoneme, viseme mapping, 3D animation

**Documentation**:
- [INDEX.md](avatar-service/INDEX.md) - Documentation navigation
- [QUICKSTART.md](avatar-service/QUICKSTART.md) - 5-minute setup
- [README.md](avatar-service/README.md) - Complete documentation

---

## Which Project to Use?

- **C++17 Project**: If you need multi-threaded file operations with JSON in C++
- **Avatar Service**: If you need text-to-animation conversion with 3D avatars

Both projects are independent and can be used separately.
