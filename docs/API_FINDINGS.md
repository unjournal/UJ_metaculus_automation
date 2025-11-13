# Metaculus API Findings

## Summary

The Metaculus public API (v2.0.0) provides read access to questions and the ability to submit forecasts, but **does not currently support creating questions programmatically**.

## Available Capabilities

### ✅ What You CAN Do

1. **Read Questions**: Get questions, posts, and community data
   - `GET /api/posts/` - List posts with filters
   - `GET /api/posts/{postId}/` - Get specific post details
   - Filter by community, status, categories, etc.

2. **Submit Forecasts**: Make predictions on existing questions
   - `POST /api/questions/forecast/` - Submit forecasts
   - Supports binary, continuous, multiple choice, conditional, and group questions

3. **Manage Forecasts**: Withdraw predictions
   - `POST /api/questions/withdraw/` - Withdraw forecasts

4. **Comment**: Participate in discussions
   - `POST /api/comments/create/` - Create comments
   - `GET /api/comments/` - Retrieve comments

5. **Download Data**: Export question and forecast data
   - `GET /api/posts/{postId}/download-data/` - Download CSVs
   - `GET /api/projects/{projectId}/download-data/` - Download project data

### ❌ What You CANNOT Do

1. **Create Questions**: No POST endpoint exists for question/post creation
2. **Edit Questions**: No UPDATE/PATCH endpoints for modifying questions
3. **Delete Questions**: No DELETE endpoints

## Authentication

All authenticated requests require an API token in the Authorization header:

```
Authorization: Token YOUR_TOKEN_HERE
```

Get your token at: https://www.metaculus.com/accounts/settings/account/#api-access

## Rate Limiting

- 1000 requests per hour

## Alternative Approaches for Question Creation

### Option 1: Request API Access
Contact the Metaculus team at `api-requests@metaculus.com` to inquire about:
- Private API access for question creation
- Partnership opportunities for The Unjournal
- Batch question upload capabilities

### Option 2: Web Interface Automation
- Use browser automation (Selenium/Playwright) to create questions
- Prepare question data programmatically, post manually
- Semi-automated workflow

### Option 3: Work with Metaculus Team Directly
- Provide question data in structured format
- Have Metaculus team create questions in batch
- Suitable for large-scale projects like Pivotal Questions

## Recommended Workflow for The Unjournal

1. **Data Preparation**: Use Python scripts to:
   - Parse Coda database
   - Validate question formats
   - Generate question text and metadata

2. **Question Creation**: Manual or via partnership with Metaculus

3. **Monitoring**: Automated scripts to:
   - Fetch forecast data
   - Track question performance
   - Analyze predictions
   - Generate reports

4. **Sync**: Keep Coda database updated with:
   - Metaculus question IDs
   - Question URLs
   - Current forecasts
   - Resolution status

## API Documentation

Official docs: https://www.metaculus.com/api/
OpenAPI schema: https://www.metaculus.com/static/openapi.yml
Contact: api-requests@metaculus.com
