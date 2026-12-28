# ============================================================
# PROGRAM: PRINT THE CONTENTS OF A DIRECTORY USING OS MODULE
# ============================================================
#
# This program demonstrates how to use Python's built-in
# "os" module to view and print all the files and folders
# present inside a directory.
#
# The OS module provides functions that allow Python programs
# to interact with the operating system, such as Windows,
# Linux, or macOS.
#
# The function used in this program is:
#
#                 os.listdir()
#
# os.listdir() returns a list containing the names of all
# files and folders inside the specified directory.
# ============================================================


# ------------------------------------------------------------
# STEP 1: IMPORT THE OS MODULE
# ------------------------------------------------------------
#
# Before using functions such as os.listdir(), we must import
# the "os" module.
#
# "os" stands for Operating System.
#
# It allows Python to communicate with the operating system
# and perform tasks related to files, folders, directories,
# and other operating-system features.
# ------------------------------------------------------------

import os


# ------------------------------------------------------------
# STEP 2: SPECIFY THE DIRECTORY PATH
# ------------------------------------------------------------
#
# Here, we store the path of the directory whose contents we
# want to see.
#
# Replace the example path below with the actual path of a
# folder on your computer.
#
# IMPORTANT FOR WINDOWS:
#
# We use double backslashes (\\) because a single backslash (\)
# has special meanings in Python strings.
#
# Example:
#
# C:\\Users\\Akshat\\Documents
#
# ------------------------------------------------------------

directory = "/"


# ------------------------------------------------------------
# STEP 3: GET THE CONTENTS OF THE DIRECTORY
# ------------------------------------------------------------
#
# The os.listdir() function looks inside the directory given
# to it and returns the names of all items present there.
#
# These items can include:
#
# • Files
# • Folders
# • Other directory entries
#
# The returned names are stored inside the variable called
# "contents".
#
# ------------------------------------------------------------

contents = os.listdir(directory)


# ------------------------------------------------------------
# STEP 4: PRINT A HEADING
# ------------------------------------------------------------
#
# This heading makes the program's output easier to understand.
# ------------------------------------------------------------

print("Contents of the directory are:")


# ------------------------------------------------------------
# STEP 5: PRINT EACH FILE AND FOLDER
# ------------------------------------------------------------
#
# "contents" contains a list of all the names found inside
# the directory.
#
# The for loop goes through the list one item at a time.
#
# For every item, the print() function displays its name on
# the screen.
#
# ------------------------------------------------------------

for item in contents:
    print(item)


# ============================================================
# END OF PROGRAM
# ============================================================