# Gmail Analyzer — Project Context & Development Blueprint

## 1. Project Overview

### Project Name
Gmail Analyzer (working name)

### Project Description

The Gmail Analyzer is a web-based, multi-provider email management and analysis system.

The main objective is to create a centralized platform where users can connect multiple email accounts from different providers, such as Gmail and Outlook, and access all their emails through one unified inbox.

The application will organize incoming emails into meaningful categories using a combination of user-defined rules, predefined classification rules, and AI-based classification.

It will also identify emails that require a response and generate short, contextually appropriate reply suggestions. These suggestions will only be inserted into the reply editor after the user explicitly approves them. The user can then modify the response and send it manually.

The application is intended to be an email analyzer and management platform, rather than simply another email client.

### Core Objectives

1. Connect multiple email accounts from different providers.
2. Collect emails from all connected accounts into one unified inbox.
3. Categorize emails automatically using customizable rules and AI.
4. Provide advanced filtering and sorting.
5. Identify emails that require a response.
6. Generate short AI-assisted reply suggestions.
7. Preserve the original email provider when replying.
8. Give users complete control over email actions and sending.

---

# 2. Supported Email Providers

The application should not be restricted to Gmail.

It should eventually support:
- Gmail
- Microsoft Outlook
- Yahoo Mail
- Other providers where integration is feasible.

### Initial Development

The first version will support:

1. Gmail through the Gmail API.
2. Outlook through Microsoft Graph API.

Other providers can be added later.

### Multi-account Support

Users should be able to connect two or more email accounts.

For example:

- Personal Gmail
- University Gmail
- Work Outlook
- Personal Outlook

All these accounts should contribute to one unified inbox.

However, the application must retain information about the original account associated with every email.

For example, if an email arrives through Outlook, replying to it must use that Outlook account.

Similarly, Gmail emails must be replied to through their respective Gmail accounts.

The application must never accidentally send a reply through the wrong account.

Authentication should use OAuth 2.0 rather than asking users to provide their email passwords.

---

# 3. Unified Inbox

The unified inbox is the central feature of the application.

All emails from connected accounts should appear in one location.

### Main Requirements

- Display emails from all connected accounts.
- Show the source email account for every message.
- Display sender, subject, preview and received date.
- Display unread/read status.
- Sort emails by newest first by default.
- Allow users to access individual email accounts when required.
- Avoid duplicate emails.
- Preserve provider-specific message and conversation identifiers.

### Email Organization

The application should have separate views or sections for:

- All Inbox
- Unread
- Important
- Archived
- Trash
- Unsorted

The user should be able to apply sorting and filtering within these sections as well.

Actions such as marking an email as read, archiving or deleting it should be reflected in the corresponding original email account.

The application should maintain synchronization between its database and the email provider.

---

# 4. Email Categorization System

Categorization is one of the most important features.

The application should use a hybrid classification approach.

This means combining:

1. User-defined rules.
2. Predefined classification rules.
3. AI-based classification.

### A. User-defined rules

Users should be able to create their own rules to organize incoming emails.

Examples:

Rule 1:

IF sender domain contains `university.edu`

THEN category = Academics.

Rule 2:

IF sender is `orders@amazon.in`

THEN category = Promotions.

Rule 3:

IF email belongs to a particular account

THEN category = Personal.

Possible rule conditions include:

- Sender email address.
- Sender domain.
- Email subject.
- Keywords.
- Receiving account.
- Other relevant email attributes.

Users should have control over these rules.

### B. Predefined rules

The application should also have some built-in classification capabilities.

Examples:

- Promotions
- Social
- Spam
- Finance
- Notifications

These can help categorize common types of emails without requiring users to configure everything manually.

### C. AI-based categorization

AI should handle emails that cannot be classified confidently through existing rules.

It should analyze relevant email information and suggest suitable categories.

For example:

An email about an upcoming university examination could be categorized as Academics.

An email about an online purchase could be categorized as Promotions or Finance, depending on its content and the user's rules.

### D. Multiple Categories

An email should be allowed to belong to multiple categories.

For example, a university email could belong to:

- Academics
- Important

### E. Unsorted Category

If an email cannot be classified, it should automatically go into Unsorted.

The application should not force an uncertain classification.

### Suggested Categories

- Placements
- Academics
- Finance
- Social
- Promotions
- Spam
- Important
- Unsorted

Users should also be able to create their own categories.

---

# 5. Sorting and Filtering

The application should provide at least three levels of sorting/filtering.

These should work together rather than being mutually exclusive.

### Level 1: Account Selection

The user can select:

- All accounts
- A particular Gmail account
- A particular Outlook account
- Any other connected account.

### Level 2: Standard Sorting

The application should support sorting by:

- Newest first
- Oldest first
- Unread first
- Important first
- Sender
- Account

### Level 3: Category-Based Filtering

Users should be able to filter emails by:

- Academics
- Placements
- Finance
- Social
- Promotions
- Custom categories
- Unsorted

### Combined Filtering Example

Outlook Account → Unread First → Academics.

All three filters should apply simultaneously.

### Search

The application should have a global search feature.

By default, searches should cover all connected accounts.

Users should also be able to combine search with the available filters.

For example:

Searching for "exam schedule" should search all connected accounts unless the user explicitly selects a particular account.

Search should consider relevant fields such as:

- Sender
- Subject
- Email content, when available
- Keywords

---

# 6. Email Synchronization

The application should synchronize emails automatically.

The intended workflow is:

1. User opens the website.
2. The backend checks connected email accounts.
3. An initial synchronization begins.
4. New emails and relevant changes are fetched.
5. The database is updated.
6. The unified inbox displays the latest information.
7. Automatic periodic synchronization continues.

### Synchronization Strategy

The initial synchronization should fetch the relevant existing emails.

Subsequent synchronizations should use incremental fetching instead of downloading the entire inbox repeatedly.

Examples:

- Gmail History API.
- Microsoft Graph Delta Queries.

This should reduce unnecessary API requests and improve performance.

### Periodic Synchronization

A background scheduler should periodically check connected accounts.

The initial proposed interval is five minutes.

The exact interval should be configurable later.

The system should track the last successful synchronization for every account.

The application should also handle:

- Failed synchronization.
- Expired access tokens.
- Token refresh.
- Network interruptions.
- Duplicate messages.
- Provider API rate limits.

The current agreed behavior is initial synchronization when the website opens, followed by periodic automatic synchronization.

Whether synchronization should continue when the user closes the website remains to be finalized.

---

# 7. AI-Assisted Reply Generation

This is another major feature.

The application should identify emails that require a response and generate short, relevant reply suggestions.

### Reply Generation Workflow

1. An incoming email is analyzed.
2. The application determines whether the email requires a response.
3. If a response is required, the email is flagged.
4. An AI model analyzes the email's context.
5. A short reply suggestion is generated.
6. The suggestion is displayed to the user.
7. The user can accept or reject the suggestion.
8. If accepted, the suggested text is inserted into the reply editor.
9. The user can modify the response.
10. The user manually sends the email.

### Example

Incoming email:

"Hello, would you be available for a meeting tomorrow at 11 AM to discuss the project?"

Suggested response:

"Yes, I'm available tomorrow at 11 AM. We can discuss the project then."

### Important Requirements

- Replies should be short and contextually relevant.
- The AI should understand the context of the incoming email.
- The writing style should be inferred from the email and its context rather than requiring the user to select a style manually.
- Suggestions should not automatically appear in the reply textbox.
- The user must explicitly confirm before inserting a suggestion.
- The user must be able to edit the suggested text.
- Sending must always require explicit human action.

**The AI must never send an email automatically.**

### Provider-Specific Replying

Replies must be sent using the same account and provider that received the original email.

The application should preserve the original conversation/thread relationship.

For Gmail, this means using the appropriate Gmail message and thread identifiers.

For Outlook, the corresponding Microsoft Graph conversation and reply functionality should be used.

---

# 8. Technology Stack

The application will be developed as a website.

The following technology stack has been selected or proposed.

## Frontend

React + TypeScript

Responsibilities:

- Unified inbox interface.
- Account management.
- Email display.
- Search and filtering.
- Category management.
- Reply editor.
- Dashboard.

## Backend

Python + FastAPI

Responsibilities:

- API endpoints.
- Email provider integrations.
- Authentication.
- Email synchronization.
- Email processing.
- Categorization.
- AI integration.
- Reply generation.
- Draft management.

Python has been preferred because of its ecosystem for AI, language models and text processing.

## Database

PostgreSQL

Responsibilities:

- Connected accounts.
- Email metadata.
- Categories.
- User-defined rules.
- Email status.
- Drafts.
- Synchronization information.

SQLAlchemy will be used as the ORM.

Alembic will handle database migrations.

## Email Integrations

Gmail API:
- Fetch emails.
- Read message details.
- Manage email status.
- Create and send replies.

Microsoft Graph API:
- Fetch Outlook emails.
- Read message details.
- Manage email status.
- Reply through Outlook.

## AI Integration

An external LLM API is the proposed approach.

Responsibilities:

- Email classification.
- Determining whether a response is required.
- Generating concise reply suggestions.
- Understanding email context.

The exact AI provider and model are yet to be selected.

---

# 9. Proposed Backend Libraries

- FastAPI — Backend framework.
- SQLAlchemy — Database ORM.
- PostgreSQL driver — Database connectivity.
- Pydantic — Data validation.
- Alembic — Database migrations.
- HTTPX — Asynchronous HTTP requests.
- APScheduler — Periodic synchronization.
- python-dotenv — Environment variable management.
- pytest — Testing.

The exact dependency versions should be selected during project setup.

---

# 10. Backend Architecture

The backend should use a modular architecture.

A particularly important design decision is to separate email provider integrations from the rest of the application.

Gmail and Outlook should each have their own provider-specific implementation.

Both should convert retrieved emails into a common internal email format.

This allows the rest of the application to work without needing to know which provider an email came from.

### Proposed Architecture

Frontend:

React + TypeScript

↓

Backend:

FastAPI

↓

Core Services:

- Account Management
- Email Synchronization
- Email Processing
- Categorization
- Search and Filtering
- AI Reply Generation
- Draft Management

↓

Provider Integrations:

- Gmail Adapter
- Outlook Adapter

↓

Database:

PostgreSQL

### Common Email Representation

Every email should have a standardized internal representation.

Example:

```json
{
    "provider": "gmail",
    "account_id": 1,
    "provider_message_id": "message_123",
    "sender": "professor@example.com",
    "subject": "Project Discussion",
    "received_at": "2026-12-05T10:30:00",
    "is_read": false,
    "categories": ["Academics", "Important"]
}
```

This is an illustrative structure, not the final database schema.

Provider-specific identifiers should always be preserved.

---

# 11. Database Storage Strategy

The selected approach is metadata-based storage.

The application should primarily store email metadata rather than permanently downloading and storing every attachment and complete email.

Relevant metadata includes:

- Email ID.
- Provider message ID.
- Account ID.
- Sender.
- Recipient.
- Subject.
- Received timestamp.
- Read/unread status.
- Archive status.
- Categories.
- Thread/conversation identifier.
- Synchronization information.

Email bodies can be fetched from the provider when required, depending on the final implementation.

The application should not unnecessarily store attachments.

OAuth credentials and refresh tokens must be handled securely and never stored as plain-text secrets.

---

# 12. Proposed Project Structure

```text
email-analyser/
│
├── backend/
│   │
│   ├── app/
│   │   │
│   │   ├── main.py
│   │   ├── config.py
│   │   │
│   │   ├── api/
│   │   │
│   │   ├── models/
│   │   │
│   │   ├── schemas/
│   │   │
│   │   ├── services/
│   │   │
│   │   ├── providers/
│   │   │   ├── gmail/
│   │   │   └── outlook/
│   │   │
│   │   ├── database/
│   │   │
│   │   └── scheduler/
│   │
│   ├── tests/
│   │
│   └── requirements.txt
│
├── frontend/
│
├── .gitignore
│
└── README.md
```

The structure can evolve as development progresses.

---

# 13. Development Roadmap

Development should follow three major phases.

## Phase 1: MVP — Must Have

The initial version should prioritize the core functionality.

1. Connect at least two Gmail/Outlook accounts.
2. Fetch emails from connected accounts.
3. Create a unified inbox.
4. Identify the account associated with each email.
5. Display emails newest first.
6. Implement basic email categorization.
7. Support the main categories.
8. Flag emails that require replies.
9. Generate suggested replies.
10. Require human confirmation before inserting suggestions.
11. Allow users to edit and manually send replies.

The initial provider combination will be one Gmail account and one Outlook account.

## Phase 2: Additional Functionality

Once the MVP works:

1. Advanced search.
2. Multiple filtering and sorting options.
3. User-defined categorization rules.
4. Dashboard showing emails per category.
5. Dashboard showing emails per account.
6. Duplicate email detection.
7. Read/unread management.
8. Archive and trash functionality.
9. Editable AI-generated drafts.
10. Improved synchronization.

## Phase 3: Advanced Intelligence

If time permits:

1. Priority scoring.
2. Urgent email alerts.
3. Daily email digest.
4. AI-assisted category correction.
5. Learning from user corrections.
6. Improved email classification.
7. More advanced AI analysis.

---

# 14. Development Rules and GitHub Workflow

The project should follow the development rules provided in the hackathon instructions.

### GitHub

- Push changes to GitHub at least every 30 minutes.
- Create one branch per feature.
- Merge branches using pull requests.
- Keep the main branch stable.
- Use meaningful commit messages.

### Environment Variables

- Create `.env` for sensitive configuration.
- Add `.env` to `.gitignore` before the first commit.
- Never upload API keys, OAuth secrets or credentials to GitHub.

### Email Safety

- Use personal or test accounts during development.
- Do not use college email accounts for testing.
- Only generate draft replies.
- Nothing should be sent without explicit human approval.

### Development Fallback

If authentication or account sign-in causes problems for more than 20 minutes, use sample emails and continue developing the remaining features.

This prevents authentication issues from blocking the entire project.

---

# 15. Immediate Development Plan

The first milestone should establish a working backend foundation.

### Step 1: Environment Setup

- Create the GitHub repository.
- Set up the project directories.
- Create a Python virtual environment.
- Install the initial dependencies.
- Configure `.gitignore`.
- Set up FastAPI.

### Step 2: Database Setup

- Install/configure PostgreSQL.
- Connect PostgreSQL to FastAPI.
- Set up SQLAlchemy.
- Configure Alembic.
- Design the initial database models.

### Step 3: Core Backend

- Create the initial API endpoints.
- Implement account management.
- Implement the common email representation.
- Establish the provider adapter structure.

### Step 4: Email Integration

- Configure Google Cloud OAuth.
- Connect a Gmail account.
- Configure Microsoft Entra application registration and OAuth.
- Connect an Outlook account.
- Fetch emails from both providers.

### Step 5: Unified Inbox

- Normalize retrieved emails.
- Store relevant metadata.
- Implement duplicate detection.
- Display emails from both providers together.

### Step 6: Synchronization

- Implement initial synchronization on website opening.
- Implement periodic synchronization.
- Add incremental fetching.
- Handle token refresh and synchronization failures.

### Step 7: Categorization and AI

- Implement user-defined rules.
- Add predefined categories.
- Integrate AI classification.
- Implement reply-needed detection.
- Generate reply suggestions.

### Step 8: Frontend and Final Features

- Build the unified inbox.
- Implement account selection.
- Implement search and filters.
- Build the reply editor.
- Implement manual sending through the correct provider.
- Add dashboard and advanced features.

---

# 16. Important Architectural Principles

These principles should guide the entire project.

1. **Provider independence:** Gmail and Outlook integrations must remain separate from core email processing.

2. **Unified representation:** All providers should convert their emails into a common internal format.

3. **Human control:** AI may analyze, classify and suggest, but sending requires user approval and action.

4. **Security:** OAuth credentials, tokens and user data must be handled securely.

5. **Incremental synchronization:** Avoid repeatedly downloading the entire inbox.

6. **Modularity:** Each feature should have a clear responsibility and should be independently testable.

7. **Scalability:** Adding another email provider should not require rewriting the entire application.

8. **Maintainability:** Prefer readable, well-organized code over unnecessarily complicated abstractions.

---

# 17. Final Project Vision

The final application should provide users with a centralized place to manage their emails, regardless of which email provider they use.

A user should be able to connect personal, university and work accounts, view all emails in one inbox, automatically organize them, search across accounts, identify important messages and receive AI-generated reply suggestions.

The application should reduce the effort required to manage multiple inboxes without taking away the user's control over their communication.

**The central idea: One platform. Multiple email accounts. One organized inbox. Intelligent assistance. Complete user control.**