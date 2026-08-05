import requests


class HTTPTool:

    def get(self, url, **kwargs):

        try:

            r = requests.get(

                url,

                timeout=30,

                **kwargs,

            )

            return {

                "status": r.status_code,

                "text": r.text,

                "json": self._safe_json(r),

            }

        except Exception as e:

            return {

                "status": 0,

                "error": str(e),

            }

    def post(self, url, data=None, json=None, **kwargs):

        try:

            r = requests.post(

                url,

                data=data,

                json=json,

                timeout=30,

                **kwargs,

            )

            return {

                "status": r.status_code,

                "text": r.text,

                "json": self._safe_json(r),

            }

        except Exception as e:

            return {

                "status": 0,

                "error": str(e),

            }

    @staticmethod
    def _safe_json(response):

        try:

            return response.json()

        except Exception:

            return None