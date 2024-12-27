#!/bin/bash

# Ascii art title
echo -e "\033[0;34m"
cat << "EOF"
   _____ __                  __ 
  / ___// /________  _______/ /_
  \__ \/ __/ ___/ / / / ___/ __/
 ___/ / /_/ /  / /_/ / /__/ /_  
/____/\__/_/   \__,_/\___/\__/       
coded by: John Hernandez
EOF
echo -e "\033[0m"

# Define the maximum depth level for 'tree'
LEVEL=33

# Define the results file and ensure it's empty before starting
RESULT_FILE="results.txt"
> "$RESULT_FILE"

# Print the directory structure with 'tree'
echo "Directory Structure:" >> "$RESULT_FILE"
tree -L "$LEVEL" >> "$RESULT_FILE"

# Add a separator for file contents
echo -e "\nFile Contents:" >> "$RESULT_FILE"

# Function to check if the file is a text-based file
is_text_file() {
    local file_type=$(file --mime-type -b "$1")
    case "$file_type" in
        text/*|application/json|application/xml|application/javascript)
            return 0 ;;
        *)
            return 1 ;;
    esac
}

# Use 'find' to get all files in the directory up to the desired depth level and 'cat' to display their contents
find . -maxdepth "$LEVEL" -type f | while read file; do
    if [[ "$file" != "$RESULT_FILE" ]]; then  # Check to avoid processing the results file itself
        if is_text_file "$file"; then
            echo -e "\n\n===== Contents of: $file =====" >> "$RESULT_FILE"
            cat "$file" >> "$RESULT_FILE"
        else
            echo -e "\n\n===== Skipping non-text file: $file =====" >> "$RESULT_FILE"
        fi
    fi
done

echo "Results saved to $RESULT_FILE"
