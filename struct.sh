#!/bin/bash

# Ensure the script is executable (Self-Permission Automation)
if [[ ! -x "$0" ]]; then
    echo "🔓 Making script executable..."
    chmod +x "$0"
fi

# Ensure 'tree' is installed
if ! command -v tree &>/dev/null; then
    echo "'tree' is not installed. Installing..."
    sudo apt-get install -y tree || sudo yum install -y tree || sudo pacman -S --noconfirm tree
else
    echo "'tree' is installed. Proceeding..."
fi

# ASCII Art Title
echo -e "\033[0;34m"
cat << "EOF"
   _____ __                  __ 
  / ___// /________  _______/ /_
  \__ \/ __/ ___/ / / / ___/ __/
 ___/ / /_/ /  / /_/ / /__/ /_  
/____/\__/_/   \__,_/\___/\__/       
coded by: John Daemon
EOF
echo -e "\033[0m"

# Define the maximum depth level for 'tree'
LEVEL=33

# Define the results file and ensure it's empty before starting
RESULT_FILE="results.txt"
> "$RESULT_FILE"

# Print the directory structure with 'tree' (excluding sensitive directories)
echo "Directory Structure (excluding sensitive folders):" >> "$RESULT_FILE"
tree -L "$LEVEL" -I "node_modules|.next|.git|.cache|dist|build|venv|.venv|__pycache__|logs|migrations" >> "$RESULT_FILE"

# Add a separator for file contents
echo -e "\nFile Contents:" >> "$RESULT_FILE"

# Function to check if the file is a text-based file
is_text_file() {
    local file_type
    file_type=$(file --mime-type -b "$1")
    case "$file_type" in
        text/*|application/json|application/xml|application/javascript)
            return 0 ;;
        *)
            return 1 ;;
    esac
}

# Use 'find' to get all files, explicitly excluding sensitive directories and files
find . -maxdepth "$LEVEL" -type f \
    ! -path "*/node_modules/*" \
    ! -path "*/.next/*" \
    ! -path "*/.git/*" \
    ! -path "*/.cache/*" \
    ! -path "*/dist/*" \
    ! -path "*/build/*" \
    ! -path "*/venv/*" \
    ! -path "*/.venv/*" \
    ! -path "*/__pycache__/*" \
    ! -path "*/logs/*" \
    ! -path "*/migrations/*" \
    ! -name ".env" \
    ! -name ".env.local" \
    ! -name ".env.production" \
    ! -name ".npmrc" \
    ! -name ".yarnrc" \
    ! -name "package-lock.json" \
    ! -name "yarn.lock" \
    ! -name ".gitignore" \
    ! -name ".DS_Store" \
    ! -name "*.log" \
    ! -name "*.sqlite" \
    ! -name "*.db" \
    ! -name "*.pyc" \
    ! -name "*.pyo" \
    ! -name "*.so" \
    ! -name "*.o" \
    ! -name "*.a" \
    ! -name "*.exe" \
    ! -name "*.dll" \
    ! -name "*.min.js" \
    ! -name "*.min.css" \
    ! -name "*.png" \
    ! -name "*.jpg" \
    ! -name "*.jpeg" \
    ! -name "*.gif" \
    ! -name "*.mp4" \
    ! -name "*.svg" \
    ! -name "*.pdf" \
    ! -name "*.docx" \
    ! -name "*.pptx" \
    ! -name "*.json" \
    ! -name "struct.sh" | while read -r file; do  # FIXED PIPE POSITION
        if [[ "$file" != "$RESULT_FILE" ]]; then
            if is_text_file "$file"; then
                echo -e "\n\n===== Contents of: $file =====" >> "$RESULT_FILE"
                cat "$file" >> "$RESULT_FILE"
            else
                echo -e "\n\n===== Skipping non-text file: $file =====" >> "$RESULT_FILE"
            fi
        fi
    done

echo "✅ Results saved to $RESULT_FILE"
