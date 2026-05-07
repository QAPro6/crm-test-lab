import requests

class ApiClient:
    def __init__(self, base_url, headers):
        self.base_url = base_url
        self.headers = headers

    def get(self, path, **kwargs):
        return requests.get(self.base_url + path, headers=self.headers, timeout=15, **kwargs)

    def post(self, path, json=None, **kwargs):
        return requests.post(self.base_url + path, headers=self.headers, json=json, timeout=15, **kwargs)

    def patch(self, path, json=None, **kwargs):
        return requests.patch(self.base_url + path, headers=self.headers, json=json, timeout=15, **kwargs)

    def delete(self, path, **kwargs):
        return requests.delete(self.base_url + path, headers=self.headers, timeout=15, **kwargs)