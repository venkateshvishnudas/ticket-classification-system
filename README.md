# Ticket Classification System

## Overview
This application is a minimal ticket classification system built as a stateless MVP. The purpose is to classify tickets uploaded via CSV with `ticket_id` and `ticket_body` fields. It provides a front-end for easy CSV upload and displays classified tickets based on a predefined rule-based logic.

## System Architecture
- **Frontend**: React-based interface with drag-and-drop CSV upload.
- **Backend**: FastAPI service that processes CSVs, classifies tickets, and responds with classified data.
- **Scalability**: Designed with a clear path to database integration to persist data and allow more complex operations.

## Frontend-Backend Interaction
- Users upload a CSV file to the frontend.
- The frontend sends the file to the backend.
- The backend processes the file and returns classified tickets.

## API Flow
1. `POST /upload-csv/`: Accepts a CSV file, processes it, and returns classified tickets.

## Classification Rules
- Tickets are classified based on keywords within the ticket body:
  - Contains 'error': classified as **Error**
  - Contains 'request': classified as **Request**
  - Contains 'inquiry': classified as **Inquiry**
  - Contains 'feedback': classified as **Feedback**
  - Otherwise, classified as **Other**

## Proposed Database Design
- While currently stateless, propose using a relational database to store tickets, keeping ticket history, and enhancing classification with machine learning models.