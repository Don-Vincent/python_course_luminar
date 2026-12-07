# File Handling
# ==================
# File handling in Python uses the built-in open() function alongside a with statement to safely read, write, and manage files
# create, read, write, update

# different modes
# =====
# create mode   >> "x"  Exclusive, Creates a new file; raises FileExistsError if it already exists.
# read mode     >> "r"  Default mode. Opens a file for reading; raises FileNotFoundError if missing.
# write mode    >> "w"  Opens for writing. Overwrites existing content completely. create file it its missing
# append mode   >> "a"  Opens for writing. Adds new data to the end without erasing existing content. create file if its missing
