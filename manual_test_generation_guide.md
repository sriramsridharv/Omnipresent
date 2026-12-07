# Manual Test Case Generation Guide

This guide explains how to generate test cases from FRD documents manually or using AI tools.

---

## Understanding the Process

### Step 1: Read and Analyze the FRD

**What to Look For:**
- Feature descriptions and objectives
- Acceptance criteria (often numbered)
- Business rules and constraints
- Preconditions and assumptions
- User roles and permissions

**Example from Your FRD:**
```
Scenario 1:
Given two or more available offers have identical specifications and each has a different color name,
When the carousel loads,
Then they appear as one Multicolor card with one color choice per offer.
```

**Key Elements Extracted:**
- **Precondition:** Two or more available offers with identical specs and different colors
- **Action:** Carousel loads
- **Expected Result:** One Multicolor card with color choices

---

### Step 2: Identify Test Categories

For each requirement, create tests in this order:

1. **Happy Path (Positive Tests)**
   - Normal, expected behavior
   - Primary use cases
   - Example: Offers with identical specs combine correctly

2. **Negative Tests**
   - What shouldn't happen
   - Error conditions
   - Invalid inputs
   - Example: Unavailable offers are not shown

3. **Boundary/Edge Cases**
   - Limits and boundaries
   - Edge situations
   - Example: Tied lowest-price scenarios

4. **Variations**
   - Same test with different data
   - Different products, colors, regions
   - Example: Test with 2 colors, 3 colors, 4 colors

---

### Step 3: Write Test Cases Following the Format

**CSV Format:**
```
Test Case ID,Summary,Action,Data,Expected Result,CRQ (Region),Environment (JET ID),Test Repository Path
```

**Field Definitions:**

**Test Case ID:**
- Format: TC_001, TC_002, TC_003...
- Increment for each NEW test case
- Leave blank for variations

**Summary:**
- Business-focused title
- Max 60 characters
- Example: "Verify offers combine into Multicolor card"

**Action:**
- Numbered steps
- Separated by semicolons
- Example: "1. Navigate to Offer Page; 2. Verify offers; 3. Check card"

**Data:**
- Start with: "Req: [ID];"
- Add preconditions: "Pre-req: [conditions];"
- Add role: "Role: [role]"
- Example: "Req: CONFIGURE-88; Pre-req: Two offers with identical specs; Role: Customer"

**Expected Result:**
- Specific, measurable outcome
- What should happen
- Example: "Offers appear as one Multicolor card with color choices"

**CRQ (Region):**
- GLOBAL unless specified otherwise
- Can be AMER, EMEA, APJC if specified

**Environment (JET ID):**
- Your test environment ID
- Example: UAT-001, SIT-002

**Test Repository Path:**
- Path where test will be stored
- Example: /tests/uat/offer_page/multicolor_cards

---

### Step 4: Create Variations

**When to Create Variations:**
- Same business objective
- Same outcome category
- Different data (colors, products, regions)

**Example:**
```
TC_001,Verify offers combine,1. Navigate; 2. Verify 2 colors,Req: CONFIGURE-88; Pre-req: 2 colors,Offers combine,GLOBAL,UAT-001,/tests/uat
,Verify offers combine (3 colors),1. Navigate; 2. Verify 3 colors,Req: CONFIGURE-88; Pre-req: 3 colors,Offers combine,GLOBAL,UAT-001,/tests/uat
,Verify offers combine (4 colors),1. Navigate; 2. Verify 4 colors,Req: CONFIGURE-88; Pre-req: 4 colors,Offers combine,GLOBAL,UAT-001,/tests/uat
```

**When to Create NEW Test Case ID:**
- Different business rule
- Different workflow
- Different outcome category (success vs failure)

---

### Step 5: Review and Refine

**Checklist:**
- [ ] All acceptance criteria covered
- [ ] No duplicate test cases
- [ ] Happy path tests first
- [ ] Negative tests included
- [ ] Boundary/edge cases covered
- [ ] Variations grouped correctly
- [ ] CSV format correct
- [ ] No empty fields (except variation ID/Summary)
- [ ] Quotes escaped properly

---

## Example: Complete Test Case Development

### Scenario from FRD:
```
Scenario 1:
Given two or more available offers have identical specifications and each has a different color name,
When the carousel loads,
Then they appear as one Multicolor card with one color choice per offer.
```

### Test Case 1 (Happy Path):
```
TC_001,Verify offers with identical specs and different colors combine into Multicolor card,1. Navigate to Offer Page; 2. Verify offers with identical Processor OS Memory Storage Display and Graphic Card but different colors; 3. Verify they appear as one Multicolor card with color choices,Req: CONFIGURE-88; Pre-req: Two or more available offers with identical specs and different color names; Role: Customer,Offers appear as one Multicolor card with one color choice per offer,GLOBAL,UAT-001,/tests/uat/offer_page/multicolor_cards
```

### Test Case 1 Variations:
```
,Verify offers with identical specs and different colors combine (variation 1),1. Navigate to Offer Page; 2. Verify offers with identical specs and 3 different colors; 3. Verify they appear as one Multicolor card with 3 color choices,Req: CONFIGURE-88; Pre-req: Three available offers with identical specs and different color names; Role: Customer,Offers appear as one Multicolor card with 3 color choices,GLOBAL,UAT-001,/tests/uat/offer_page/multicolor_cards
,Verify offers with identical specs and different colors combine (variation 2),1. Navigate to Offer Page; 2. Verify offers with identical specs and 4 different colors; 3. Verify they appear as one Multicolor card with 4 color choices,Req: CONFIGURE-88; Pre-req: Four available offers with identical specs and different color names; Role: Customer,Offers appear as one Multicolor card with 4 color choices,GLOBAL,UAT-001,/tests/uat/offer_page/multicolor_cards
```

### Test Case 2 (Negative):
```
TC_002,Verify offers differing in six specs remain as separate cards,1. Navigate to Offer Page; 2. Verify offers with different Processor; 3. Verify they appear as separate cards not combined,Req: CONFIGURE-88; Pre-req: Two offers with different Processor specifications; Role: Customer,Offers are shown as separate cards not combined,GLOBAL,UAT-001,/tests/uat/offer_page/multicolor_cards
```

---

## Using AI Tools for Test Generation

### Option 1: Use Devin (Me)
Just ask me to generate test cases from your FRD document. I can:
- Read the FRD
- Analyze requirements
- Generate comprehensive test cases
- Follow your exact CSV format
- Create variations automatically

**Example:**
```
"Generate test cases from this FRD document following the CSV format in my specifications"
```

### Option 2: Use Claude API (If You Get API Key)
1. Get API key from https://console.anthropic.com/
2. Use the script I created: `standalone_frd_test_generator_claude.py`
3. Run: `python standalone_frd_test_generator_claude.py --frd-file frd.txt --output test_cases.csv`

### Option 3: Use OpenAI API (If You Add Credits)
1. Add credits at https://platform.openai.com/settings/organization/billing/
2. Use the script: `standalone_frd_test_generator.py`
3. Run: `python standalone_frd_test_generator.py --frd-file frd.txt --output test_cases.csv`

### Option 4: Use Dell DSX (If You Get Access)
1. Get DSX API key from Dell internal portal
2. I can modify the script to use Dell's AI gateway
3. Same usage as OpenAI/Claude

---

## Best Practices

### 1. Clear Requirements
- Ensure FRD has clear acceptance criteria
- Include requirement IDs for traceability
- Document business rules explicitly

### 2. Comprehensive Coverage
- Cover all acceptance criteria
- Include positive, negative, and edge cases
- Test all user roles if applicable

### 3. Realistic Test Data
- Use realistic business data
- Include preconditions
- Document assumptions

### 4. Maintainable Tests
- One test case = one business objective
- Clear, reproducible steps
- Specific expected results

### 5. Traceability
- Link to requirement IDs
- Document test repository paths
- Include environment information

---

## Common Mistakes to Avoid

### Mistake 1: Too Many Variations
**Wrong:** Creating new test case ID for every color/product
**Right:** Group variations under one test case ID

### Mistake 2: Missing Negative Tests
**Wrong:** Only testing happy path
**Right:** Include what shouldn't happen

### Mistake 3: Vague Expected Results
**Wrong:** "Page loads correctly"
**Right:** "Offers appear as one Multicolor card with color choices"

### Mistake 4: Duplicate Test Cases
**Wrong:** Testing the same rule multiple times
**Right:** Each test validates a unique business rule

### Mistake 5: Wrong CSV Format
**Wrong:** Using curly quotes, missing fields
**Right:** Straight ASCII quotes, all fields filled

---

## Automation Opportunities

Once you have test cases, you can:

1. **Automate with Playwright**
   - Convert test cases to Playwright scripts
   - Use your existing `dts-uat-playwright-projects`

2. **Integrate with Jira**
   - Import CSV to your Unified Test Case Generator
   - Auto-create Jira test issues

3. **Generate Test Data**
   - Use AI to generate test data for each test
   - Create data-driven tests

4. **Auto-Update Test Cases**
   - When FRD changes, regenerate test cases
   - Track changes between versions

---

## Next Steps for You

1. **Practice Manual Generation**
   - Take a small FRD section
   - Try writing 5-10 test cases manually
   - Follow the format exactly

2. **Use AI for Larger Documents**
   - For complex FRDs, use AI (Devin, Claude, OpenAI)
   - Review and refine the output
   - Add your domain knowledge

3. **Build Your Own Template**
   - Create a test case template
   - Reuse for similar features
   - Standardize across your team

4. **Integrate with Your Tools**
   - Import CSV to Unified Test Case Generator
   - Create Jira issues automatically
   - Run tests with Playwright

---

## Summary

The key to effective test case generation is:
1. **Understand the requirements thoroughly**
2. **Follow a structured approach** (Happy → Negative → Boundary)
3. **Use the exact format specified**
4. **Review and refine** for quality
5. **Leverage AI tools** for efficiency

You can do this manually for simple requirements, or use AI (like me) for complex documents. The process is the same - AI just makes it faster.

---

**Need Help?** Just ask me to generate test cases from any FRD document, and I'll do it following your exact specifications!
