# Image Downloader & URL Structure – Python Requests

## Description

This is a beginner-level Python project developed using the Requests library. The project demonstrates how to download images from the internet and save them locally using Python.

Along with image downloading, the project explores the fundamentals of URLs, their different components, and commonly used HTTP methods in REST APIs.

The main objective is to understand how HTTP requests work, how Python communicates with web servers, and how resources can be retrieved from the internet.

## Features

- Downloads images directly from URLs.
- Uses HTTP GET requests to retrieve image data.
- Saves downloaded images in the local project directory.
- Handles binary image data using Python file operations.
- Explores the structure and components of URLs.
- Introduces common HTTP methods used in REST APIs.

## Technologies & Libraries Used

- **Python** – Main programming language.
- **Requests** – Sends HTTP requests and retrieves online resources.
- **Pathlib** – Handles file paths and saves images locally.

## Project Structure

```text
Image-Downloader/
│
├── main.py
├── urls.png
├── http_status_code.png
└── README.md
```

The image files are generated automatically when the program runs successfully.

## Installation

**1. Clone the repository**

```bash
git clone <your-repository-link>
```

**2. Navigate to the project directory**

```bash
cd Image-Downloader
```

**3. Install the required library**

```bash
pip install requests
```

## How to Run

Execute the Python file:

```bash
python main.py
```

The program will send GET requests to the specified image URLs, retrieve their binary content, and save the images in the same directory as the Python script.

## Concepts Practiced

### 1. HTTP Requests

Understanding how Python communicates with web servers using HTTP GET requests.

### 2. Image Downloading

Retrieving image content from online URLs and saving it locally using binary file handling (`wb` mode).

### 3. URL Structure

Understanding the different components of a URL:

- **Scheme:** Protocol used, such as HTTP or HTTPS.
- **Domain:** Website or server address.
- **Path:** Identifies a specific resource or endpoint.
- **Query Parameters:** Additional information passed through the URL.

### 4. HTTP Status Codes

Introduction to HTTP response status codes and their meanings, such as:

- 200 – OK
- 301 – Moved Permanently
- 400 – Bad Request
- 403 – Forbidden
- 404 – Not Found
- 500 – Internal Server Error

### 5. REST API Methods

Understanding commonly used HTTP methods:

| Method | Purpose |
|---|---|
| GET | Retrieve data |
| POST | Create new data |
| PUT | Update existing data |
| DELETE | Delete data |

Example API endpoints:

```text
GET    /books
POST   /books
GET    /books/{bookID}
PUT    /books/{bookID}
DELETE /books/{bookID}
```

## Learning Objective

This project focuses on building a foundation in HTTP communication, URL structures, image downloading, and REST API fundamentals.

It also helps develop an understanding of how Python's Requests library can be used to interact with online resources and web services.

## Future Improvements

- Add error handling for failed HTTP requests.
- Check response status codes before saving files.
- Support downloading multiple images dynamically.
- Allow users to enter image URLs through input.
- Validate downloaded file formats automatically.

---

**Note:** This project is created purely for educational purposes and to practice Python programming and HTTP fundamentals.
