# Coding Assistant Agentic tool

This is a CLI agent tool that:

* Accepts a coding task (e.g., "strings aren't splitting in my app, pweeze fix 🥺👉🏽👈🏽")
* Chooses from a set of predefined functions to work on the task, for example:
* Scan the files in a directory
* Read a file's contents
* Overwrite a file's contents
* Execute the Python interpreter on a file
* Repeats step 2 until the task is complete (or it fails miserably, which is possible)



## Prerequisites

- Python 3.10+ installed (see the bookbot project for help if you don't already have it)
- The uv project/package manager (installation docs)
- Access to a Unix-like shell (e.g. zsh or bash)

## Setup

