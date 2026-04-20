# AI-Powered Email Assistant

An intelligent email processing system that classifies emails, generates responses, summarizes content, and prioritizes messages.

##  Features

- Auto-classify emails (urgent, spam, newsletter, personal)
- Generate AI-powered responses
- Summarize long emails
- Priority scoring system
- Smart search functionality
- Local caching for performance optimization

##  Architecture

Pipeline:

Email → Classification → Response → Summary → Priority → Cache → Search

##  AI Modes

This project supports two modes:

### 1. Mock Mode (Default)
- No API key required
- Uses simulated AI responses
- Ideal for development and testing

### 2. Real AI Mode
- Requires Claude API key
- Add to `.env` file:
