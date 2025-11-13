# Next Steps for UJ Metaculus Automation

## Immediate Actions

### 1. Contact Metaculus for Question Creation Access
Email `api-requests@metaculus.com` with:
- Explain The Unjournal's Pivotal Questions project
- Request API access for question creation
- Mention partnership opportunities
- Reference this as an academic/research initiative

**Draft Email**:
```
Subject: API Access Request - The Unjournal Pivotal Questions Project

Hi Metaculus Team,

I'm reaching out on behalf of The Unjournal (https://unjournal.org), an initiative to evaluate
open-access research. We're working on the Pivotal Questions project, which identifies crucial
research questions that impact high-stakes funding and policy decisions.

We'd like to integrate our questions with Metaculus to leverage the forecasting community's
insights. We have 20+ operationalized questions ready to post to our community:
https://www.metaculus.com/c/unjournal/

Current situation:
- We can read data via your API
- We need to create questions programmatically
- We're building automation tools for ongoing question management

Questions:
1. Is there API access for question creation?
2. Can we arrange a partnership for batch question uploads?
3. Are there best practices for academic projects like ours?

Looking forward to working together!

Best regards,
[Your name]
The Unjournal
```

### 2. Build Data Analysis Tools (Can Start Now)

Even without question creation, we can build useful tools:

#### A. Fetch & Analyze Existing Questions
```bash
python scripts/analyze_unjournal_questions.py
```
- Download all Unjournal community questions
- Analyze forecast patterns
- Track question performance

#### B. Monitor Specific Questions
- Set up automated checks for new forecasts
- Alert when community predictions change significantly
- Generate weekly reports

#### C. Data Export for Research
- Export forecast data for analysis
- Create visualizations
- Compare forecaster performance

### 3. Prepare Question Data

Create structured data for all Pivotal Questions:
- Parse Coda database
- Format for Metaculus
- Validate operationalizations
- Generate preview documents

## Development Roadmap

### Phase 1: Current (Data Collection & Analysis)
- ✅ API client implemented
- ✅ Authentication working
- ✅ Can fetch questions and forecasts
- 🔄 Build analysis tools
- 🔄 Create monitoring scripts

### Phase 2: Question Creation (Pending API Access)
- Contact Metaculus team
- Get API access or partnership
- Implement question creation
- Batch upload Pivotal Questions

### Phase 3: Full Automation
- Automated question posting
- Coda ↔ Metaculus sync
- Performance tracking
- Automated reports
- Research insights

## Quick Wins (What We Can Build Today)

1. **Question Analyzer**: Analyze existing Unjournal questions
2. **Forecast Tracker**: Monitor prediction changes
3. **Data Exporter**: Download data for research
4. **Report Generator**: Create weekly summaries
5. **Question Validator**: Check Pivotal Questions format

Which would you like me to build first?
