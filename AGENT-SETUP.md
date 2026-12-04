# AI Coding Agent and Development Environment Setup

This guide provides the recommended development environment and AI coding agent setup for the Mini Hackathon.

Follow these instructions before starting development.

## 1. Install the Development Tools

Make sure you have the following tools installed:

| Tool | Purpose | Installation |
|---|---|---|
| Git | Version control | https://git-scm.com/ |
| Visual Studio Code | Code editor | https://code.visualstudio.com/ |
| Node.js LTS | JavaScript runtime and package manager | https://nodejs.org/ |

Additional runtimes or tools may be required depending on your project's technology stack.

## 2. Set Up Your Git Identity

Configure your Git identity so your commits are properly attributed.

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

Verify your configuration:

```bash
git config --global --list
```

## 3. Set Up Your AI Coding Agent

Follow the installation and authentication instructions for the AI coding agent provided or approved by the organizers.

Before proceeding, verify that:

- The AI coding agent launches successfully.
- You can authenticate using your assigned credentials.
- The agent can access your project directory.
- You can send a basic prompt and receive a response.

**AI Coding Agent:** [To be confirmed by organizers]

**Installation Instructions:** [Insert official installation guide]

## 5. Responsible and Quota-Safe AI Usage

To make the most of your available AI credits:

- Use clear and specific prompts.
- Ask the agent to plan before implementing.
- Work on one feature or acceptance criterion at a time.
- Avoid repeatedly requesting complete project rewrites.
- Provide only the relevant context and files.
- Review generated code before requesting further changes.
- Monitor your remaining API credits or usage limits.

Never share your API keys, passwords, or other credentials in your GitHub repository.

## 6. Troubleshooting

| Issue | Suggested Solution |
|---|---|
| AI agent cannot authenticate | Verify your credentials and API configuration. |
| AI agent cannot access project files | Check that the correct project directory is open. |
| Usage limit reached | Stop making requests and contact an organizer. |
| Git commands are unavailable | Verify that Git is installed and accessible from your terminal. |
| Dependencies fail to install | Check the required runtime version and project instructions. |