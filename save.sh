#!/bin/bash
git add .
git commit -m "Update 2027: $(date +'%Y-%m-%d %H:%M')"
git push -u origin main
