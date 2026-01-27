# HIE-Hybrid Investment Ecosystem

## Project Structure

- **backend/**: Contains the Python FastAPI backend.

  - **functions/**: Logic for API endpoints and other backend processes.
  - **venv/**: Python virtual environment containing dependencies for the backend.

- **public/**: Static files like images and fonts for the project.

- **src/**:

  - **api/**: Route Handlers for managing server-side requests. Replaces traditional API routes.
  - **components/**: React components used across the application.
  - **constants/**: Application-wide constants.
  - **context/**: Contains the Context API for state management across components.
  - **lib/actions/**: Client and server-side actions, such as API calls or business logic.
  - **styles/**: CSS and Tailwind files for styling the application.
  - **types/**: TypeScript types and interfaces for type safety across the project.

- **styles/**: Additional global and theme CSS files for the project.

## Dependencies

- Next.js
- NextUI
- Tailwind CSS
- ESLint
- Prettier
- FastAPI (Backend)
- Python3 (Backend)
- Uvicorn (FastAPI server)
- Motor (MongoDB async driver)
- Asyncpg (PostgreSQL async driver)
- SQLAlchemy
- OpenAI API client
- Discord.py
- Python dotenv
- Clerk for social media logins

## Getting Started

### Running the Frontend (Next.js)

1. Install Node.js dependencies:

   ```bash
   npm install
   ```

2. Run the development server:
   ```bash
   npm run dev
   ```
3. Open [http://localhost:3000](http://localhost:3000) to view it in the browser.

### Running the Backend (FastAPI)

1. Navigate to the `backend` folder:

   ```bash
   cd backend
   ```

2. Activate the Python virtual environment:

   ```bash
   source venv/bin/activate
   ```

3. Install Python dependencies (if not already installed):

   ```bash
   pip install -r requirements.txt
   ```

4. Run the FastAPI server:

   ```bash
   uvicorn main:app --reload
   ```

5. Open [http://localhost:8000](http://localhost:8000) to view the backend API.
