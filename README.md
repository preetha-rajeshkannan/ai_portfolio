# Task Manager App

A full-stack task management application built with React, Express, and MongoDB.

## Features

- ✅ Create, edit, and delete tasks
- ✅ Mark tasks as complete/incomplete
- ✅ Filter tasks by status (All, Completed, Pending, Overdue)
- ✅ Set task priorities (Low, Medium, High)
- ✅ Add due dates to tasks
- ✅ Inline editing capability
- ✅ Beautiful, responsive UI with glassmorphism design
- ✅ Error handling and loading states

## Tech Stack

- **Frontend**: React 19, Tailwind CSS
- **Backend**: Express.js, Node.js
- **Database**: MongoDB
- **Styling**: Custom CSS with Tailwind utilities

## Getting Started

### Prerequisites

- Node.js (v14 or higher)
- MongoDB (running locally on port 27017)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd task-manager
   ```

2. **Install backend dependencies**
   ```bash
   cd backend
   npm install
   ```

3. **Install frontend dependencies**
   ```bash
   cd ../frontend
   npm install
   ```

### Running the Application

1. **Start MongoDB**
   Make sure MongoDB is running on your local machine (default port 27017)

2. **Start the backend server**
   ```bash
   cd backend
   npm run dev
   ```
   The backend will run on http://localhost:5000

3. **Start the frontend development server**
   ```bash
   cd frontend
   npm start
   ```
   The frontend will run on http://localhost:3000

## API Endpoints

- `GET /api/tasks` - Get all tasks
- `POST /api/tasks` - Create a new task
- `PUT /api/tasks/:id` - Update a task
- `DELETE /api/tasks/:id` - Delete a task

## Task Schema

```javascript
{
  title: String (required),
  priority: String (Low/Medium/High, default: Medium),
  completed: Boolean (default: false),
  dueDate: Date (optional),
  createdAt: Date,
  updatedAt: Date
}
```

## Usage

1. **Adding Tasks**: Enter a task title, select priority, and optionally set a due date
2. **Editing Tasks**: Click the "Edit" button on any task to modify its details
3. **Completing Tasks**: Click "Complete" to mark a task as done
4. **Filtering**: Use the filter buttons to view All, Completed, Pending, or Overdue tasks
5. **Deleting Tasks**: Click "Delete" to remove a task permanently

## Project Structure

```
task-manager/
├── backend/
│   ├── controllers/
│   ├── models/
│   ├── routes/
│   └── server.js
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── App.js
│   └── package.json
└── README.md
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.
