# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API for managing a list of books using FastAPI. Practice defining routes, validating request data, and using HTTP status codes.

## 📝 Tasks

### 🛠️ Create the FastAPI Application

#### Description
Initialize a FastAPI application and define a Pydantic model for a book.

#### Requirements
Completed program should:

- Create a `FastAPI` application
- Define a `Book` model with `title`, `author`, and `year` fields
- Run the application with Uvicorn

### 🛠️ Implement the Collection Routes

#### Description
Create routes that let clients list all books and add a new book.

#### Requirements
Completed program should:

- Return a list of books from `GET /books`
- Add a valid book from `POST /books`
- Return a new book with a unique integer `id`
- Return status code `201` when a book is created

### 🛠️ Add a Resource Route

#### Description
Create a route that retrieves a single book by its ID.

#### Requirements
Completed program should:

- Return the matching book from `GET /books/{book_id}`
- Return a `404` response with a helpful detail message when the book is not found

### 🛠️ Add Update and Delete Routes

#### Description
Complete the API by allowing clients to update and remove books.

#### Requirements
Completed program should:

- Update an existing book with `PUT /books/{book_id}`
- Delete an existing book with `DELETE /books/{book_id}`
- Return `404` when either operation is given an unknown book ID
- Run successfully with the provided starter code structure
