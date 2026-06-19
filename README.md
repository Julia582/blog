# What Growing Up Taught Me — Personal Reflections Blog

A beautiful, modern, responsive personal blog built with **Flask** and **Tailwind CSS v3**. Designed with a premium dark mode theme, subtle ambient gradients, glassmorphism cards, interactive navigation, dynamic filtering, and custom-generated artwork.

## Project Structure

```text
what-growing-up-taught-me/
├── app.py                  # Main Flask application with routes and mock database
├── requirements.txt        # Python dependency list
├── README.md               # Documentation and setup instructions
├── static/
│   └── images/             # Custom generated editorial post cover images & home banner
│       ├── banner_home.jpg
│       ├── cover_growing_up.jpg
│       ├── cover_failure.jpg
│       ├── cover_small_moments.jpg
│       ├── cover_everything_changed.jpg
│       └── cover_journey.jpg
└── templates/              # Jinja HTML templates
    ├── base.html           # Main base layout with navbar, background blobs, tailwind CDN, & footer
    ├── index.html          # Homepage with hero section, quotes, and call-to-action banner
    ├── stories.html        # Story archive page with client-side dynamic category filtering
    ├── post.html           # Reading layout with cover photo and related posts carousel
    ├── about.html          # Personal bio, interactive milestone timeline, and contact form
    └── 404.html            # Custom page not found error handler
```

## Features

- **Responsive Design**: Custom responsive navigation layout with mobile sidebar drawer.
- **Rich Dark Theme**: Custom dark slate color palette, overlay glows, and blur gradients.
- **Glassmorphism Components**: Floating cards, buttons, and contact forms using modern backdrop filters.
- **Dynamic Content**: Powered by Jinja templates rendering JSON-based article mock database.
- **Category Filtering**: Instant, interactive client-side category tags ("Growth", "Lessons", "Inspiration", "Memories", "Travel").
- **Share Option**: Automatic copy-to-clipboard functionality to share individual reflections.
- **Ready for Production**: Complete with custom error handling (`404.html`) and standard `requirements.txt`.

## Getting Started

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your computer.

### 2. Installation
Navigate into the project directory and install the required dependencies:

```bash
pip install -r requirements.txt
```

### 3. Run Locally
Run the Flask application:

```bash
python app.py
```

By default, the server will start on `http://127.0.0.1:5000/`. Open this URL in your web browser.

## Deployment

To deploy this website to platforms like Heroku, Render, or Railway:
1. Ensure the `requirements.txt` file is present.
2. Setup the start command to use `gunicorn` (included in requirements) for production scaling:
   ```bash
   gunicorn app:app
   ```
3. No external database or setup is required.
