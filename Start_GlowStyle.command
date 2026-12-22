#!/bin/bash
cd "$(dirname "$0")"
(sleep 3 && open "http://127.0.0.1:8000") &
/Library/Frameworks/Python.framework/Versions/3.13/bin/python3 portal_app.py
