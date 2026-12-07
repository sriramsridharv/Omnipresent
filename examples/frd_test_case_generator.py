#!/usr/bin/env python3
"""
FRD Test Case Generator - Example Usage
Demonstrates how to use the FRDTestCaseAgent to generate test cases from FRD documents
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agents import FRDTestCaseAgent
from src.utils import load_file, save_csv, setup_logger


def main():
    """Main function to demonstrate FRD test case generation"""

    # Setup logging
    setup_logger(log_level="INFO", log_file="logs/frd_test_case_generator.log")

    # Initialize the agent
    agent = FRDTestCaseAgent()

    # Example 1: Generate test cases from FRD file
    print("=" * 80)
    print("Example 1: Generate test cases from FRD file")
    print("=" * 80)

    frd_file = "FRD - Agent Smith Offer Page UX.docx"
    environment_id = "UAT-ENV-001"
    repo_path = "/tests/uat/offer_page"

    try:
        # Load FRD content
        print(f"\nLoading FRD from: {frd_file}")
        frd_content = load_file(frd_file)

        # Generate test cases
        print("Generating test cases...")
        result = agent.generate_test_cases_from_frd(
            frd_content=frd_content,
            environment_id=environment_id,
            repo_path=repo_path,
        )

        print(f"\nResult: {result['message']}")

        # Note: In production, you would execute the CrewAI task here
        # For now, this demonstrates the setup

    except FileNotFoundError:
        print(f"FRD file not found: {frd_file}")
        print("Using sample FRD content instead...")

        # Sample FRD content
        sample_frd = """
        Functional Requirement: User Login

        Requirement ID: REQ-001
        Priority: High

        Description:
        Users should be able to log in to the system using their username and password.

        Acceptance Criteria:
        1. User can login with valid credentials
        2. Invalid credentials show error message
        3. Password field should mask input
        4. User is redirected to dashboard after successful login
        5. Session timeout after 30 minutes of inactivity

        Business Rules:
        - Username must be valid email address
        - Password must be at least 8 characters
        - Maximum 3 failed login attempts before account lockout
        - Account locked for 15 minutes after lockout
        """

        result = agent.generate_test_cases_from_frd(
            frd_content=sample_frd,
            environment_id=environment_id,
            repo_path=repo_path,
        )

        print(f"\nResult: {result['message']}")

    # Example 2: Generate test cases from text input
    print("\n" + "=" * 80)
    print("Example 2: Generate test cases from text input")
    print("=" * 80)

    sample_requirements = """
    User Story: As a customer, I want to add items to my cart so that I can purchase them.

    Acceptance Criteria:
    - Customer can add single item to cart
    - Customer can add multiple items to cart
    - Cart shows total price
    - Customer can remove items from cart
    - Customer can update quantity
    """

    result = agent.generate_test_cases_from_frd(
        frd_content=sample_requirements,
        environment_id="UAT-ENV-002",
        repo_path="/tests/uat/shopping_cart",
    )

    print(f"\nResult: {result['message']}")

    # Example 3: Continue generation (if output was truncated)
    print("\n" + "=" * 80)
    print("Example 3: Continue test case generation")
    print("=" * 80)

    result = agent.continue_test_cases(
        last_test_case_id="TC_050",
        frd_content=sample_requirements,
        environment_id="UAT-ENV-002",
        repo_path="/tests/uat/shopping_cart",
    )

    print(f"\nResult: {result['message']}")

    # Example 4: Validate CSV output
    print("\n" + "=" * 80)
    print("Example 4: Validate CSV output")
    print("=" * 80)

    sample_csv = """Test Case ID,Summary,Action,Data,Expected Result,CRQ (Region),Environment (JET ID),Test Repository Path
TC_001,Verify user login with valid credentials,1. Enter valid username; 2. Enter valid password; 3. Click login button,Req: REQ-001; Pre-req: User account exists; Role: Customer,User is redirected to dashboard,GLOBAL,UAT-ENV-001,/tests/uat/login"""

    validation = agent.validate_csv_output(sample_csv)
    print(f"\nValidation: {validation}")

    # Example 5: Parse test cases from CSV
    print("\n" + "=" * 80)
    print("Example 5: Parse test cases from CSV")
    print("=" * 80)

    test_cases = agent.parse_test_cases_from_csv(sample_csv)
    print(f"\nParsed {len(test_cases)} test cases:")
    for tc in test_cases:
        print(f"  - {tc['Test Case ID']}: {tc['Summary']}")

    print("\n" + "=" * 80)
    print("Examples completed!")
    print("=" * 80)


if __name__ == "__main__":
    main()
