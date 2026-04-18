import sqlite3
import time
import tornado.ioloop
import tornado.web

DB = "users.db"

def now_micro():
    return int(time.time() * 1000000)

def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            created_at INTEGER,
            updated_at INTEGER
        )
    """)
    conn.commit()
    conn.close()

class BaseHandler(tornado.web.RequestHandler):
    def write_json(self, data):
        self.set_header("Content-Type", "application/json")
        self.write(data)

class UsersHandler(BaseHandler):
    def get(self):
        page_num = int(self.get_argument("page_num", 1))
        page_size = int(self.get_argument("page_size", 10))
        offset = (page_num - 1) * page_size

        conn = sqlite3.connect(DB)
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()

        cur.execute("""
            SELECT * FROM users
            ORDER BY created_at DESC
            LIMIT ? OFFSET ?
        """, (page_size, offset))

        users = [dict(row) for row in cur.fetchall()]
        conn.close()

        self.write_json({
            "result": True,
            "users": users
        })

    def post(self):
        name = self.get_body_argument("name", "").strip()

        if not name:
            self.set_status(400)
            return self.write_json({
                "result": False,
                "message": "name is required"
            })

        ts = now_micro()

        conn = sqlite3.connect(DB)
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO users(name, created_at, updated_at)
            VALUES (?, ?, ?)
        """, (name, ts, ts))
        conn.commit()

        user_id = cur.lastrowid
        conn.close()

        self.write_json({
            "result": True,
            "user": {
                "id": user_id,
                "name": name,
                "created_at": ts,
                "updated_at": ts
            }
        })

class UserDetailHandler(BaseHandler):
    def get(self, user_id):
        conn = sqlite3.connect(DB)
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE id=?", (user_id,))
        row = cur.fetchone()
        conn.close()

        if not row:
            self.set_status(404)
            return self.write_json({
                "result": False,
                "message": "user not found"
            })

        self.write_json({
            "result": True,
            "user": dict(row)
        })

def make_app():
    return tornado.web.Application([
        (r"/users", UsersHandler),
        (r"/users/([0-9]+)", UserDetailHandler),
    ], debug=True)

if __name__ == "__main__":
    init_db()
    app = make_app()
    app.listen(6001)
    print("User Service running on port 6001")
    tornado.ioloop.IOLoop.current().start()