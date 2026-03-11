# 🌀 Pulse — Mini Social Media App

A full-featured social media application with a Django REST API backend and a beautiful, modern frontend SPA.

---

## ✨ Features

| Feature | Description |
|---|---|
| 👤 User Profiles | Rich profiles with bio, location, website, avatar |
| 📝 Posts | Create, view, and delete text posts |
| 💬 Comments | Threaded comments on every post |
| ❤️ Likes | Toggle likes with real-time counters |
| 👥 Follow System | Follow/unfollow users, followers/following lists |
| 🔍 Search | Search users and posts |
| 🏠 Feed | Personalized feed from followed users |
| 🌎 Explore | Discover all users and posts |

---

## 🗂️ Project Structure

```
socialmedia/
├── frontend/
│   └── index.html          # Standalone SPA (no backend needed to demo)
│
└── backend/                # Django REST API
    ├── manage.py
    ├── requirements.txt
    ├── socialmedia/
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    └── core/
        ├── models.py        # DB models: Profile, Post, Comment, Like, Follow
        ├── serializers.py   # DRF serializers
        ├── views.py         # API views
        ├── api_urls.py      # API routes
        ├── urls.py          # Template routes
        ├── signals.py       # Auto-create profiles
        └── apps.py
```

---

## 🚀 Quick Start (Frontend Only — No Backend Needed)

Just open `frontend/index.html` in any browser!

**Demo accounts:**
- `alice` / `password123`
- `bob` / `password123`
- `carol` / `password123`
- `dave` / `password123`

---

## 🔧 Backend Setup (Django)

### 1. Install dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Run migrations
```bash
python manage.py makemigrations core
python manage.py migrate
```

### 3. Create a superuser (optional)
```bash
python manage.py createsuperuser
```

### 4. Seed demo data (optional)
```python
# In Django shell: python manage.py shell
from django.contrib.auth.models import User
from core.models import UserProfile, Post, Follow

# Create users
alice = User.objects.create_user('alice', 'alice@example.com', 'password123', first_name='Alice', last_name='Chen')
bob = User.objects.create_user('bob', 'bob@example.com', 'password123', first_name='Bob', last_name='Martinez')

# Create posts
Post.objects.create(author=alice, content="Hello world! My first post on Pulse. 🌀")
Post.objects.create(author=bob, content="Great platform! Following everyone here.")

# Follow
Follow.objects.create(follower=alice, following=bob)
```

### 5. Start the server
```bash
python manage.py runserver
```

The API will be at: `http://localhost:8000/api/`

---

## 📡 API Endpoints

### Authentication
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Create new account |
| POST | `/api/auth/login/` | Sign in, get token |
| POST | `/api/auth/logout/` | Sign out |

### Users
| Method | Endpoint | Description |
| GET | `/api/users/me/` | Get current user |
| PUT | `/api/users/me/update/` | Update profile |
| GET | `/api/users/{username}/` | Get user profile |
| GET | `/api/users/{username}/posts/` | Get user's posts |
| GET | `/api/users/{username}/followers/` | Get followers list |
| GET | `/api/users/{username}/following/` | Get following list |
| GET | `/api/users/search/?q=query` | Search users |

### Posts
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/feed/` | Personalized feed |
| GET | `/api/explore/` | All posts |
| POST | `/api/posts/` | Create post |
| GET | `/api/posts/{id}/` | Get single post |
| DELETE | `/api/posts/{id}/delete/` | Delete post |

### Interactions
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/posts/{id}/like/` | Toggle like |
| GET | `/api/posts/{id}/comments/` | Get comments |
| POST | `/api/posts/{id}/comments/create/` | Add comment |
| DELETE | `/api/comments/{id}/delete/` | Delete comment |
| POST | `/api/follow/{user_id}/` | Toggle follow |

---

## 🗄️ Database Schema

### UserProfile
- `user` → OneToOne → Django User
- `bio`, `avatar`, `website`, `location`
- `created_at`

### Post
- `author` → ForeignKey → User
- `content` (max 2000 chars)
- `image` (optional)
- `created_at`, `updated_at`

### Comment
- `author` → ForeignKey → User
- `post` → ForeignKey → Post
- `content` (max 1000 chars)
- `created_at`

### Like
- `user` → ForeignKey → User
- `post` → ForeignKey → Post
- Unique together: `(user, post)`

### Follow
- `follower` → ForeignKey → User
- `following` → ForeignKey → User
- Unique together: `(follower, following)`

---

## 🎨 Frontend Architecture

The frontend is a self-contained Single Page Application (SPA):

- **No frameworks** — pure HTML, CSS, and vanilla JavaScript
- **In-memory mock DB** — runs without any backend
- **Seamless routing** — client-side navigation between pages
- **Real-time UI** — instant like/follow/comment updates
- **Responsive** — works on mobile, tablet, and desktop

To connect to the real Django backend, update the `BASE_URL` constant in `frontend/index.html`:
```javascript
const BASE_URL = 'http://localhost:8000/api';
```
And replace the mock `API.*` calls with real `fetch()` calls to the endpoints above.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3 (custom properties, animations), Vanilla JS |
| Backend | Python 3.12, Django 4.2, Django REST Framework |
| Database | SQLite (dev) / PostgreSQL (prod) |
| Auth | Token-based (DRF AuthToken) |
| Media | Django + Pillow for image uploads |

---

## 📝 License

MIT — use freely for learning and building!
