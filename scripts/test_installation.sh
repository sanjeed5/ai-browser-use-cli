#!/bin/bash

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[0;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}=======================================${NC}"
echo -e "${BLUE}   Browser Use CLI - Installation Test ${NC}"
echo -e "${BLUE}=======================================${NC}"

# Function to check if a command was successful
check_status() {
  if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Success${NC}"
    return 0
  else
    echo -e "${RED}✗ Failed${NC}"
    return 1
  fi
}

# Step 1: Check prerequisites
echo -e "\n${YELLOW}Step 1: Checking prerequisites...${NC}"
python browser_use_starter/verify_setup.py
VERIFY_STATUS=$?

if [ $VERIFY_STATUS -ne 0 ]; then
  echo -e "\n${RED}Prerequisite check failed. Please fix the issues before continuing.${NC}"
  echo -e "${YELLOW}See TESTING.md for detailed instructions.${NC}"
  exit 1
fi

# Step 2: Install package if needed
echo -e "\n${YELLOW}Step 2: Installing package...${NC}"
if command -v uv &> /dev/null; then
  echo "Using uv to install package..."
  uv pip install -e .
  check_status
else
  echo "Using pip to install package..."
  pip install -e .
  check_status
fi

# Step 3: Run browser test
echo -e "\n${YELLOW}Step 3: Running browser test...${NC}"
python browser_use_starter/test_browser.py
BROWSER_TEST_STATUS=$?

if [ $BROWSER_TEST_STATUS -ne 0 ]; then
  echo -e "\n${RED}Browser test failed. See error messages above.${NC}"
  exit 1
fi

# Step 4: Run a simple task with the agent
echo -e "\n${YELLOW}Step 4: Running a simple task with the agent...${NC}"
echo -e "${BLUE}This will open a browser and perform a simple search.${NC}"
echo -e "${BLUE}Press Ctrl+C to skip this step if needed.${NC}"

read -p "Press Enter to continue or Ctrl+C to skip... " -n 1 -r

echo -e "\n${BLUE}Running agent with a simple task...${NC}"
python browser_use_starter/agent.py "Go to google.com and search for 'browser automation test'"
AGENT_STATUS=$?

if [ $AGENT_STATUS -ne 0 ]; then
  echo -e "\n${RED}Agent test failed. See error messages above.${NC}"
  exit 1
fi

# Final summary
echo -e "\n${GREEN}=======================================${NC}"
echo -e "${GREEN}   Installation Test Complete!         ${NC}"
echo -e "${GREEN}=======================================${NC}"
echo -e "\n${GREEN}All tests passed successfully!${NC}"
echo -e "You can now use the Browser Use CLI tool."
echo -e "Try running: ${BLUE}browser-task \"Your task here\"${NC}"

exit 0 