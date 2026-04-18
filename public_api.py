import tornado.ioloop
import tornado.web
import requests
import json

LISTING_URL = "http://localhost:6000"
USER_URL = "http://localhost:6001"
TIMEOUT = 3


class BaseHandler(tornado.web.RequestHandler):
    def write_json(self, data, status=200):
        self.set_status(status)
        self.set_header("Content-Type", "application/json")
        self.write(data)

    def parse_json_body(self):
        try:
            return json.loads(self.request.body or "{}")
        except json.JSONDecodeError:
            self.write_json({
                "result": False,
                "message": "invalid json body"
            }, 400)
            return None


class PublicUsersHandler(BaseHandler):
    def post(self):
        body = self.parse_json_body()
        if body is None:
            return

        try:
            res = requests.post(
                f"{USER_URL}/users",
                data=body,
                timeout=TIMEOUT
            )
            self.write_json(res.json(), res.status_code)

        except requests.RequestException:
            self.write_json({
                "result": False,
                "message": "user service unavailable"
            }, 503)


class PublicListingsHandler(BaseHandler):
    def get(self):
        params = {
            "page_num": self.get_argument("page_num", 1),
            "page_size": self.get_argument("page_size", 10)
        }

        user_id = self.get_argument("user_id", None)
        if user_id:
            params["user_id"] = user_id

        try:
            listing_res = requests.get(
                f"{LISTING_URL}/listings",
                params=params,
                timeout=TIMEOUT
            ).json()

            listings = listing_res.get("listings", [])

            for item in listings:
                try:
                    user_res = requests.get(
                        f"{USER_URL}/users/{item['user_id']}",
                        timeout=TIMEOUT
                    ).json()

                    item["user"] = user_res.get("user")

                except requests.RequestException:
                    item["user"] = None

            self.write_json({
                "result": True,
                "listings": listings
            })

        except requests.RequestException:
            self.write_json({
                "result": False,
                "message": "listing service unavailable"
            }, 503)

    def post(self):
        body = self.parse_json_body()
        if body is None:
            return

        try:
            res = requests.post(
                f"{LISTING_URL}/listings",
                data=body,
                timeout=TIMEOUT
            )
            self.write_json(res.json(), res.status_code)

        except requests.RequestException:
            self.write_json({
                "result": False,
                "message": "listing service unavailable"
            }, 503)


def make_app():
    return tornado.web.Application([
        (r"/public-api/users", PublicUsersHandler),
        (r"/public-api/listings", PublicListingsHandler),
    ], debug=True)


if __name__ == "__main__":
    app = make_app()
    app.listen(7001)
    print("Public API running on port 7001")
    tornado.ioloop.IOLoop.current().start()