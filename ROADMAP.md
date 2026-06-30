# Bookmark Manager - Learning Roadmap

## Architecture (Strict Layered Approach)
```text
app/
├── api/          (routes only, no business logic)
├── services/     (business logic)
├── repositories/ (DB access, no business logic)
├── schemas/      (Pydantic models)
├── models/       (SQLAlchemy models)
├── core/         (config, security, db session)
└── tests/
```

## Features (Built one at a time)

### [x] Feature 1: Authentication
- User registration
- Login with JWT access + refresh tokens
- Password hashing with bcrypt
- *Homework:* Figure out why refresh tokens get rotated on use.

### [ ] Feature 2: Bookmark CRUD
- Create, Read, Update, Delete for bookmarks.
- Fields: url, title, tags.
- Relationships: Tags as many-to-many, User-owned bookmarks.
- *Homework:* After building, try to DELETE another user's bookmark by using its ID directly in the API. Figure out why it works, and what check is missing to prevent it (Authorization vs Authentication).

### [ ] Feature 3: Search and Pagination
- Search/filter bookmarks by tag and title.
- Implement pagination.
- *Constraint:* Do NOT add a database index on the tag/title search columns (leave search slow for future EXPLAIN ANALYZE debugging).
- *Homework:* Use PostgreSQL's `EXPLAIN ANALYZE` on the search query to see how many rows the DB scans. Then add a proper index and run `EXPLAIN ANALYZE` again to see the real performance difference.

### [ ] Feature 4: Security
- Basic rate limiting on the login endpoint.
- *Homework:* After implementing rate limiting, restart the uvicorn server and try to brute-force login again. Figure out why the rate limiter completely resets on server restart and why that makes it useless in a real production environment with multiple server instances.

## Critical Learning Rules
1. **Stop and Explain:** After building EACH feature, explain:
   - (a) What files were created/changed and why.
   - (b) Design decisions and alternatives.
   - (c) One specific thing to try to break or debug before moving on.
2. **No Hand-holding:** Keep explanations honest and technical.
3. **No Premature Optimization/DevOps:** Do NOT add Docker, deployment, or tests automatically until all 4 features are built. Let the learner write the first test.
4. **Step-by-step:** Wait for confirmation of understanding before moving to the next feature.
