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

# Bookmark Manager — Learning Roadmap & Progress Tracker

**Goal:** Get hired as a backend engineer. Build this project to close specific gaps (indexes, JWT internals, git rebase) while reinforcing what's already solid (architecture, request flow).

**Rule for using this file:** Don't check a box until you've done the "Proof of Understanding" for that item — not just read the explanation Antigravity gave you. Update this file yourself after each session.

---

## How to work each feature (repeat for every feature below)

1. **Let Antigravity build ONE feature** (not multiple at once)
2. **Run it yourself** before reading the code — hit the actual endpoints in `/docs`
3. **Trace the request path by hand**: API route → Schema → Service → Repository → Model/DB
4. **Do the planted "homework"** (the deliberate bug/gap) — find it yourself first, don't ask Antigravity for the answer immediately
5. **Write your own answer** in the "My Understanding" section below — a few sentences, your own words
6. **Then** ask Antigravity to confirm/correct your answer
7. Only then check the box and move to the next feature

---

## Feature 1: Authentication — [x] Built / [x] Understood

- [x] User registration
- [x] Login with JWT access + refresh tokens
- [x] Password hashing with bcrypt

**Homework:** Figure out why refresh tokens get rotated on use.

**Proof of Understanding (do all 3 before checking "Understood" above):**
- [x] Tested: does the OLD refresh token still work after rotation? (Result: Yes, it still works)
- [x] Traced `/auth/login` end to end, file by file (api → schema → service → repository → security)
- [x] Traced `/auth/refresh` end to end and found exactly where (or if) the old token gets invalidated

**My Understanding (write in your own words):**
1. Why rotate refresh tokens on use?
   > To prevent a stolen refresh token from being used indefinitely. When rotated (statefully), the old one is invalidated, protecting the account.
2. What's the damage radius if an access token is stolen vs. a refresh token?
   > Access token: 30 minutes of account access. Refresh token: 7 days of account access (can generate infinite access tokens).
3. Where does the old refresh token actually get invalidated in this code? (file + line/function)
   > It doesn't! That is the bug. `jwt.decode` in `app/services/auth.py` (`refresh_tokens` method) just mathematically verifies the token, it doesn't check the DB to invalidate it.

---

## Feature 2: Bookmark CRUD — [ ] Built / [ ] Understood

- [ ] Create, Read, Update, Delete for bookmarks
- [ ] Fields: url, title, tags
- [ ] Relationships: tags as many-to-many, bookmarks owned by user

**Homework (planted bug):** Try to DELETE another user's bookmark by passing its ID directly. Figure out why it works, and what's missing.

**Proof of Understanding:**
- [ ] Actually tried deleting another user's bookmark via the API — confirmed it works (the bug is real, not hypothetical)
- [ ] Identified exactly which layer is missing the ownership check (API? Service? Repository?)
- [ ] Fixed it myself (or reviewed Antigravity's fix line by line and could explain why it works)

**My Understanding:**
1. What's the difference between Authentication and Authorization, in this specific bug?
   >
2. Which layer should own the "is this your bookmark?" check, and why that layer specifically?
   >

---

## Feature 3: Search & Pagination — [ ] Built / [ ] Understood

- [ ] Search/filter bookmarks by tag and title
- [ ] Pagination
- [ ] **Constraint:** no index added yet — left slow on purpose

**Homework:** Run `EXPLAIN ANALYZE` on the search query before adding an index, then add an index and run it again.

**Proof of Understanding:**
- [ ] Seeded the table with a realistic amount of data (1,000+ rows minimum — 5 rows won't show a difference)
- [ ] Ran `EXPLAIN ANALYZE` before the index — recorded the result
- [ ] Added the index, ran `EXPLAIN ANALYZE` again — recorded the result
- [ ] Can explain what changed (Seq Scan → Index Scan, or similar)

**My Understanding:**
1. Before index — what did the query plan show? (rows scanned, execution time)
   >
2. After index — what changed?
   >
3. In plain language, why does an index make this faster? (not "it's a unique ID" — what data structure, what's actually happening)
   >

---

## Feature 4: Security / Rate Limiting — [ ] Built / [ ] Understood

- [ ] Basic rate limiting on the login endpoint

**Homework:** Restart the server and try to brute-force login again. Figure out why the rate limiter resets, and why that's a real production problem.

**Proof of Understanding:**
- [ ] Tested: confirmed rate limit resets on restart
- [ ] Identified what kind of storage would survive a restart and work across multiple server instances (this is a hint toward Redis — don't look it up immediately, reason about what property the storage needs first)

**My Understanding:**
1. Why does an in-memory rate limiter fail across multiple server instances, not just on restart?
   >
2. What would you need to change to fix this properly?
   >

---

## Outstanding Gaps From Diagnostic (track separately, not feature-specific)

- [ ] **Git rebase** — actually do one on a throwaway branch, don't just read about it. Date done: _____
- [ ] **JWT statelessness** — can confidently answer "does the server query the DB to verify a JWT?" Date confirmed: _____

---

## After All 4 Features: Next Steps (don't start early)

- [ ] Write the first test myself (with Antigravity reviewing only, not writing)
- [ ] Add Docker
- [ ] Deploy publicly (Railway/Fly.io/VPS)
- [ ] Pick ONE advanced feature (Redis caching / Celery / WebSockets) — not all three
- [ ] Trace 15-20 endpoints in a real open-source FastAPI repo
- [ ] Make 1-2 small real OSS contributions (docs or small bugs first)
- [ ] Write up architecture decisions in the project README for recruiters/interviewers

---

## Session Log (add an entry every time you sit down to work on this)

### 2026-06-30
- **What I worked on:** Deep dive into Auth logic, JWT lifecycles, and Project Architecture. Pushed code to GitHub and created first issue.
- **What I'm stuck on:** Need to implement Stateful Refresh Token Rotation to fix the token reuse bug.
- **What I figured out:** Why repositories/services use classes (state injection) vs `security.py` using pure functions. Why we use `try/except` for JWT decoding. The fatal flaw of stateless Refresh Tokens.